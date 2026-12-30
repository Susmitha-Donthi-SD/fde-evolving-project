"""Retriever interface. Every answer must cite document and section."""

import re
from functools import lru_cache

from sdc.domain import Citation
from sdc.rag.ingest import SopChunk, load_sops

_WORD = re.compile(r"[a-z]+")


@lru_cache
def _index() -> tuple[SopChunk, ...]:
    return tuple(load_sops())


def _tokens(text: str) -> set[str]:
    return {w for w in _WORD.findall(text.lower().replace("_", " ")) if len(w) > 2}


def retrieve(query: str, top_k: int = 3) -> list[Citation]:
    """Naive keyword-overlap baseline. TODO(sprint-2): Bedrock KB ``retrieve`` API."""
    q = _tokens(query)
    scored = [(len(q & _tokens(c.text + " " + c.section)), c) for c in _index()]
    ranked = sorted((s for s in scored if s[0] > 0), key=lambda s: s[0], reverse=True)
    return [
        Citation(document=c.document, section=c.section, snippet=c.text[:200])
        for _, c in ranked[:top_k]
    ]
