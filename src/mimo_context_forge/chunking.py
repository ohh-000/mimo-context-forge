from __future__ import annotations

import hashlib
import re
from .models import SourceDocument, Chunk


def normalize_words(text: str) -> list[str]:
    return re.findall(r"[\w\u4e00-\u9fff.-]+", text.lower())


def chunk_documents(docs: list[SourceDocument], chunk_size: int = 180) -> list[Chunk]:
    chunks: list[Chunk] = []
    for doc in docs:
        words = normalize_words(doc.text)
        if not words:
            continue
        for index, start in enumerate(range(0, len(words), chunk_size)):
            piece = " ".join(words[start : start + chunk_size])
            digest = hashlib.sha1(f"{doc.path}:{index}:{piece}".encode()).hexdigest()[:10]
            chunks.append(Chunk(id=f"ctx-{digest}", source=doc.path.as_posix(), index=index, text=piece))
    return chunks
