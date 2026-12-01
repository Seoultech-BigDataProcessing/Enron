"""Map에 보내는 묶음 글에서 엔티티·관계 인용 번호를 지우고 graphrag global 검색을 그대로 돌린다.
`run_questions.py --strip-citations`가 부른다. 방법과 근거는 docs/mapreduce.md의 할 일 1번(나 방식)에 있다.

graphrag의 api.global_search와 같은 순서로 검색 엔진을 만들고, 묶음 함수(build_context)가 만든 묶음 글에서
[Data: Entities (...); Relationships (...)]만 지운 뒤 stream_search를 그대로 부른다. 그래서 묶음 구성(보고서 섞기와
12,000토큰 묶기), 동시 실행 수, Map·Reduce 호출과 스트리밍 Reduce는 작업 전과 같고, Map에 보내는 묶음 글만 짧아진다.
Map 지시문은 이 모듈이 아니라 설정(global_search.map_prompt)으로 바꾼다 (`run_questions.py --map-prompt`).
"""
from __future__ import annotations

import re
from typing import Any

CITATION = re.compile(r"[ \t]*\[Data:[^\]]*\]")  # 앞의 공백까지 지운다. 줄바꿈은 남긴다
DROPPED_KINDS = re.compile(r"(Entities|Relationships)\b")
# 괄호가 빠진 인용 "[Data: Entities (1, 2]; Relationships (3)]"은 CITATION이 앞부분만 지워 "; Relationships (3)]"이 남는다.
# 보고서 945에 한 번 나온다.
ORPHAN = re.compile(r"[ \t]*;[ \t]*(?:Entities|Relationships)[ \t]*\([^()\[\]]*\)\]")


def strip_citations(text: str) -> str:
    """[Data: ...] 안에서 Entities와 Relationships 부분을 지운다. 다른 종류(예: Reports)가 함께 있으면 그것만 남긴다.

    Map은 보고서 번호만 인용하므로 보고서 본문 속 엔티티·관계 번호는 쓰지 않는다.
    """
    def fix(m: re.Match) -> str:
        raw = m.group(0)
        lead = raw[: len(raw) - len(raw.lstrip(" \t"))]
        parts = [p.strip() for p in raw.strip(" \t")[len("[Data:"):-1].split(";")]
        keep = [p for p in parts if p and not DROPPED_KINDS.match(p)]
        return f"{lead}[Data: {'; '.join(keep)}]" if keep else ""

    return ORPHAN.sub("", CITATION.sub(fix, text))


def build_engine(config, entities, communities, community_reports, community_level: int | None,
                 dynamic_community_selection: bool, response_type: str, callbacks: list, strip: bool = True):
    """graphrag의 global_search_streaming과 같은 방식으로 검색 엔진을 만든다. strip이면 묶음 글에서 인용을 지운다."""
    from graphrag.query.factory import get_global_search_engine
    from graphrag.query.indexer_adapters import read_indexer_communities, read_indexer_entities, read_indexer_reports
    from graphrag.utils.api import load_search_prompt

    communities_ = read_indexer_communities(communities, community_reports)
    reports = read_indexer_reports(community_reports, communities, community_level=community_level,
                                   dynamic_community_selection=dynamic_community_selection)
    entities_ = read_indexer_entities(entities, communities, community_level=community_level)
    engine = get_global_search_engine(
        config,
        reports=reports,
        entities=entities_,
        communities=communities_,
        response_type=response_type,
        dynamic_community_selection=dynamic_community_selection,
        map_system_prompt=load_search_prompt(config.global_search.map_prompt),
        reduce_system_prompt=load_search_prompt(config.global_search.reduce_prompt),
        general_knowledge_inclusion_prompt=load_search_prompt(config.global_search.knowledge_prompt),
        callbacks=callbacks,
    )
    if strip:
        original = engine.context_builder.build_context

        async def build_context(*args, **kwargs):
            result = await original(*args, **kwargs)
            result.context_chunks = [strip_citations(c) for c in result.context_chunks]
            return result

        engine.context_builder.build_context = build_context
    return engine


async def global_search(config, entities, communities, community_reports, community_level: int | None,
                        dynamic_community_selection: bool, response_type: str, query: str,
                        callbacks: list | None = None, verbose: bool = False, strip: bool = True) -> tuple[str, Any]:
    """graphrag의 api.global_search와 같다. strip이면 Map에 보내는 묶음 글에서 엔티티·관계 인용을 지운다.

    (응답, 컨텍스트 레코드)를 돌려준다. api.global_search와 반환 형식이 같다.
    """
    from graphrag.callbacks.noop_query_callbacks import NoopQueryCallbacks
    from graphrag.logger.standard_logging import init_loggers

    init_loggers(config=config, verbose=verbose, filename="query.log")
    callbacks = list(callbacks or [])
    context_data: Any = {}

    def on_context(context: Any) -> None:
        nonlocal context_data
        context_data = context

    local = NoopQueryCallbacks()
    local.on_context = on_context
    callbacks.append(local)

    engine = build_engine(config, entities, communities, community_reports, community_level,
                          dynamic_community_selection, response_type, callbacks, strip=strip)
    response = ""
    async for piece in engine.stream_search(query=query):
        response += piece
    return response, context_data
