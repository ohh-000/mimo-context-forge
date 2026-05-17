# MiMo Context Forge

**MiMo Context Forge** is a long-context agent workspace for turning large, messy project material into a structured briefing pack that an AI agent can actually use.

It was designed for builders evaluating long-context models such as **Xiaomi MiMo V2.5**. The core idea is simple: before an agent writes code, answers a research question, or drafts a proposal, it should receive a compact, evidence-backed context bundle instead of a random pile of files.

## Why this exists

Most agent workflows fail in one of two ways:

1. The model sees too little context and guesses.
2. The model sees too much raw context and loses the signal.

MiMo Context Forge sits between your files and your agent. It scans documents, code notes, transcripts, specs, or issue dumps, then produces:

- a relevance-ranked context pack
- a citation map back to source files
- a JSON manifest for downstream tools
- a Markdown brief ready for Claude Code, Cursor, OpenClaw, Hermes Agent, or any OpenAI-compatible model client

## Why MiMo V2.5 is a strong fit

MiMo V2.5's **1M-token context window** enables workflows that are awkward or impossible with smaller windows:

- multi-repository project understanding
- long meeting transcript + codebase + design doc synthesis
- agent memory replay across many prior decisions
- multilingual Chinese/English product documentation review
- multimodal expansion paths with screenshots, voice notes, and diagrams

This repo includes a local deterministic implementation so reviewers can run the workflow without API keys. The `providers/` interface is intentionally small, making it easy to plug in MiMo API calls for ranking, synthesis, or TTS narration.

## Features

- Deterministic local ranking using token-aware scoring
- Markdown, text, JSON, YAML, Python, JavaScript, TypeScript, and HTML ingestion
- Chunking with stable IDs for citations
- Evidence-first Markdown brief generation
- Machine-readable JSON output for agent pipelines
- CLI and Python API
- Example project corpus and generated sample artifacts
- Static website demo for grant/application review

## Quick start

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e .[dev]

mimo-forge examples/project-corpus \
  --goal "Prepare an agent brief for evaluating long-context MiMo workflows" \
  --out artifacts/sample-brief.md \
  --json-out artifacts/sample-manifest.json
```

Or run without installing:

```bash
python -m mimo_context_forge.cli examples/project-corpus \
  --goal "Summarize what this project needs from a 1M context model"
```

## Example output

See:

- [`artifacts/sample-brief.md`](artifacts/sample-brief.md)
- [`artifacts/sample-manifest.json`](artifacts/sample-manifest.json)
- Website: `docs/index.html`

## CLI

```bash
mimo-forge PATH --goal "what the agent needs to do" [options]
```

Options:

- `--out`: Markdown output path
- `--json-out`: JSON manifest output path
- `--max-chunks`: number of evidence chunks to include
- `--chunk-size`: approximate words per chunk
- `--include`: glob pattern, repeatable
- `--exclude`: glob pattern, repeatable

## Python API

```python
from mimo_context_forge import forge_context

result = forge_context(
    path="examples/project-corpus",
    goal="Prepare a coding agent to implement the roadmap",
    max_chunks=8,
)
print(result.markdown)
```

## Architecture

```text
source files → loader → chunker → scorer → brief composer → markdown/json outputs
                                      ↓
                              provider interface
                         local today, MiMo API next
```

## Roadmap

- [x] Local deterministic context pack generation
- [x] Static website demo
- [x] Sample corpus and outputs
- [ ] MiMo API provider for long-context reranking
- [ ] Screenshot and audio note ingestion
- [ ] Agent adapters for Hermes Agent, Claude Code, Cursor, and OpenClaw
- [ ] Web upload demo with client-side preview

## Development

```bash
pip install -e .[dev]
pytest -q
ruff check .
```

## License

MIT
