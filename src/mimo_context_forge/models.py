from __future__ import annotations

from dataclasses import dataclass, asdict
from pathlib import Path
from typing import Any


@dataclass(frozen=True)
class SourceDocument:
    path: Path
    text: str


@dataclass(frozen=True)
class Chunk:
    id: str
    source: str
    index: int
    text: str
    score: float = 0.0


@dataclass(frozen=True)
class ForgeResult:
    goal: str
    chunks: list[Chunk]
    markdown: str

    def to_dict(self) -> dict[str, Any]:
        return {
            "goal": self.goal,
            "chunks": [asdict(chunk) for chunk in self.chunks],
            "markdown": self.markdown,
        }
