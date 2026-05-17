from __future__ import annotations

from .chunking import chunk_documents
from .compose import compose_markdown
from .loader import load_documents, DEFAULT_PATTERNS, DEFAULT_EXCLUDES
from .models import ForgeResult
from .scoring import score_chunks


def forge_context(
    path: str,
    goal: str,
    max_chunks: int = 8,
    chunk_size: int = 180,
    includes: tuple[str, ...] = DEFAULT_PATTERNS,
    excludes: tuple[str, ...] = DEFAULT_EXCLUDES,
) -> ForgeResult:
    docs = load_documents(path, includes=includes, excludes=excludes)
    chunks = chunk_documents(docs, chunk_size=chunk_size)
    ranked = score_chunks(chunks, goal)[:max_chunks]
    markdown = compose_markdown(goal, ranked)
    return ForgeResult(goal=goal, chunks=ranked, markdown=markdown)
