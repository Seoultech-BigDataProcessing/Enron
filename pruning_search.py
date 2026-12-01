"""가지치기와 조기 멈춤을 넣은 global 검색 (작업 후 방식). `run_questions.py --pruning`이 부른다.

graphrag의 global 검색과 다른 점은 두 가지다. 규칙과 값을 고른 근거는 docs/pruning_method.md에 있다.
  순서  질문을 영어로 옮겨 임베딩하고, 보고서마다 세 유사도의 순위를 RRF로 합쳐 값이 큰 보고서부터 묶음에 넣는다.
        (graphrag는 보고서를 무작위로 섞는다.)
  멈춤  묶음을 WAVE개씩 보낸다. 한 차례가 끝날 때마다 reduce 입력의 점수 합 G를 구하고, 가장 최근 WINDOW묶음을
        읽는 동안 G가 GAIN(비율) 넘게 늘지 않았으면 남은 묶음을 보내지 않는다. 핵심 문장이 하나도 없으면
        2 × WAVE묶음까지 읽고 멈춘다. (graphrag는 모든 묶음을 보낸다.)
묶음을 만드는 방법, map과 reduce의 프롬프트와 호출은 graphrag 3.3.0의 것을 그대로 쓴다.
strip=True(`--pruning --strip-citations`)면 묶음을 만든 뒤 map에 보낼 글에서 엔티티·관계 인용 번호를 지운다
(mapreduce_search.py, docs/mapreduce.md). 묶음 구성과 읽는 순서는 그대로다.
"""
from __future__ import annotations

import asyncio
import time

import numpy as np
from graphrag.logger.standard_logging import init_loggers
from graphrag.query.factory import get_global_search_engine
from graphrag.query.indexer_adapters import read_indexer_communities, read_indexer_entities, read_indexer_reports
from graphrag.utils.api import load_search_prompt
from graphrag_llm.embedding import create_embedding
from graphrag_llm.utils import CompletionMessagesBuilder, gather_completion_response_async

from pruning_method import RRF_K, Graph

WAVE = 25     # W: 한 차례에 보내는 묶음 수
WINDOW = 25   # m: 늘었는지 볼 때 살펴보는 최근 묶음 수
GAIN = 0.01   # ε: reduce 입력의 점수 합이 이 비율 넘게 늘지 않으면 멈춘다
SETTINGS = {"wave": WAVE, "window": WINDOW, "gain": GAIN, "rrf_k": RRF_K}

TRANSLATE_PROMPT = ("Translate the user's question into English. "
                    "Keep names, dates and numbers unchanged. Output only the translation.")


def load_index(tables: dict, level: int) -> Graph:
    """읽을 보고서(level층까지)의 번호와 임베딩을 읽어 둔다. 실행할 때 한 번만 부른다."""
    reports = read_indexer_reports(tables["community_reports"].copy(), tables["communities"].copy(), community_level=level)
    return Graph([int(r.short_id) for r in reports])


async def question_vector(config, engine, question: str) -> tuple[str, np.ndarray]:
    """질문을 영어로 옮기고(LLM 호출 1번) 그 문장의 임베딩을 구한다(임베딩 요청 1번). 보고서가 영어로 쓰여 있다."""
    messages = CompletionMessagesBuilder().add_system_message(TRANSLATE_PROMPT).add_user_message(question).build()
    english = (await gather_completion_response_async(
        await engine.model.completion_async(messages=messages, **engine.reduce_llm_params)  # 모델 설정의 호출 옵션
    )).strip()
    embedder = create_embedding(config.get_embedding_model_config(config.embed_text.embedding_model_id))
    vector = np.array((await embedder.embedding_async(input=[english])).first_embedding, dtype=np.float32)
    return english, vector / np.linalg.norm(vector)


def reduce_gain(engine, results: list) -> int:
    """results(읽은 순서의 map 응답)로 reduce 입력을 만들 때 들어가는 핵심 문장의 점수 합. 고르는 규칙은 graphrag의 reduce와 같다."""
    points = [(p["score"], i, p["answer"]) for i, r in enumerate(results) if isinstance(r.response, list)
              for p in r.response if isinstance(p, dict) and "answer" in p and "score" in p and p["score"] > 0]
    points.sort(key=lambda p: -p[0])  # 점수가 같으면 먼저 읽은 묶음의 문장이 앞이다
    tokens = total = 0
    for score, i, answer in points:
        n = len(engine.tokenizer.encode(f"----Analyst {i + 1}----\nImportance Score: {score}\n{answer}"))
        if tokens + n > engine.max_data_tokens:
            break
        tokens += n
        total += score
    return total


async def search(config, tables: dict, level: int, response_type: str, query: str, question: str,
                 index: Graph, callbacks: list, strip: bool = False) -> tuple[str, dict]:
    """query(지시문을 붙인 프롬프트)에 답한다. 읽는 순서는 question(질문 문장)으로 정한다. (응답, 기록에 더할 값)을 돌려준다."""
    # graphrag의 api.global_search와 같은 준비
    init_loggers(config=config, verbose=False, filename="query.log")
    reports = read_indexer_reports(tables["community_reports"], tables["communities"], community_level=level)
    engine = get_global_search_engine(
        config,
        reports=reports,
        entities=read_indexer_entities(tables["entities"], tables["communities"], community_level=level),
        communities=read_indexer_communities(tables["communities"], tables["community_reports"]),
        response_type=response_type,
        map_system_prompt=load_search_prompt(config.global_search.map_prompt),
        reduce_system_prompt=load_search_prompt(config.global_search.reduce_prompt),
        general_knowledge_inclusion_prompt=load_search_prompt(config.global_search.knowledge_prompt),
        callbacks=callbacks,
    )

    # 순서 규칙: 값이 큰 보고서부터 놓고, 섞지 않고 묶음으로 나눈다
    t0 = time.perf_counter()
    english, vector = await question_vector(config, engine, question)
    by_id = {int(r.short_id): r for r in reports}
    engine.context_builder.community_reports = [by_id[index.coms[i]] for i in index.order(vector)]
    order_seconds = time.perf_counter() - t0
    context = await engine.context_builder.build_context(query=query, **{**engine.context_builder_params, "shuffle_data": False})
    chunks = context.context_chunks
    if strip:  # 맵리듀스 작업: 묶음을 만든 뒤 엔티티·관계 인용 번호만 지운다 (mapreduce_search.py)
        from mapreduce_search import strip_citations
        chunks = [strip_citations(c) for c in chunks]

    # 멈춤 규칙
    results, gains, reason = [], [], "all_read"
    while len(results) < len(chunks):
        results += await asyncio.gather(*[
            engine._map_response_single_batch(context_data=c, query=query, max_length=engine.map_max_length, **engine.map_llm_params)
            for c in chunks[len(results):len(results) + WAVE]
        ])
        k, now = len(results), reduce_gain(engine, results)
        gains.append(now)
        if now == 0:
            if k >= 2 * WAVE:
                reason = "no_key_points"
                break
        elif now - (reduce_gain(engine, results[:k - WINDOW]) if k > WINDOW else 0) <= GAIN * now:
            reason = "no_gain"
            break
    for cb in callbacks:
        cb.on_map_response_start(chunks[:len(results)])
        cb.on_map_response_end(results)

    response = ""
    async for piece in engine._stream_reduce_response(map_responses=results, query=query, max_length=engine.reduce_max_length,
                                                      model_parameters=engine.reduce_llm_params):
        response += piece
    return response, {
        "question_en": english,
        "n_batches_total": len(chunks),       # 멈추지 않았다면 읽었을 묶음 수
        "stop_reason": reason,                # no_gain: 점수 합이 늘지 않음, no_key_points: 핵심 문장이 없음, all_read: 모두 읽음
        "gains": gains,                       # 차례가 끝날 때마다의 reduce 입력 점수 합
        "order_seconds": round(order_seconds, 1),  # 번역, 임베딩, 순서 계산에 걸린 시간 (작업 전 방식에 없는 부분)
    }
