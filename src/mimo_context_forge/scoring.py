from __future__ import annotations

import math
from collections import Counter
from dataclasses import replace
from .chunking import normalize_words
from .models import Chunk

STOPWORDS = {
    "the", "and", "or", "to", "of", "in", "a", "for", "with", "on", "is", "it", "this", "that",
    "一个", "以及", "可以", "我们", "这个", "项目", "进行", "使用",
}


def score_chunks(chunks: list[Chunk], goal: str) -> list[Chunk]:
    goal_terms = [w for w in normalize_words(goal) if w not in STOPWORDS and len(w) > 1]
    if not goal_terms:
        goal_terms = normalize_words(goal)
    goal_counts = Counter(goal_terms)

    scored: list[Chunk] = []
    for chunk in chunks:
        terms = Counter(normalize_words(chunk.text))
        overlap = sum(min(count, terms.get(term, 0)) for term, count in goal_counts.items())
        density = overlap / max(1, len(terms))
        rare_bonus = sum(1 / math.sqrt(terms[term]) for term in goal_counts if terms.get(term, 0))
        source_bonus = 0.15 if any(term in chunk.source.lower() for term in goal_counts) else 0
        score = round(overlap + density + rare_bonus + source_bonus, 4)
        scored.append(replace(chunk, score=score))
    return sorted(scored, key=lambda c: (c.score, -c.index), reverse=True)
