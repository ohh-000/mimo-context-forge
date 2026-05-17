from __future__ import annotations

from .models import Chunk


def compose_markdown(goal: str, chunks: list[Chunk]) -> str:
    lines = [
        "# MiMo Context Forge Brief",
        "",
        f"**Goal:** {goal}",
        "",
        "## Executive summary",
        "",
        "This brief collects the highest-signal source chunks for an AI agent. Each evidence block includes a stable citation ID and source path so downstream model outputs can be traced back to files.",
        "",
        "## Recommended agent instructions",
        "",
        "- Use the evidence blocks below before making assumptions.",
        "- Cite chunk IDs when producing decisions, plans, or code changes.",
        "- If the task needs broader context, load the cited source files first.",
        "- For MiMo V2.5, pass the complete source bundle when the task benefits from the 1M-token window.",
        "",
        "## Evidence pack",
        "",
    ]
    for rank, chunk in enumerate(chunks, 1):
        snippet = chunk.text[:900] + ("…" if len(chunk.text) > 900 else "")
        lines.extend([
            f"### {rank}. `{chunk.id}` — {chunk.source}",
            "",
            f"Score: `{chunk.score}` · chunk index: `{chunk.index}`",
            "",
            "> " + snippet.replace("\n", "\n> "),
            "",
        ])
    return "\n".join(lines).strip() + "\n"
