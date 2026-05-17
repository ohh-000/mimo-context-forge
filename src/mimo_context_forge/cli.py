from __future__ import annotations

import argparse
import json
from pathlib import Path
from .core import forge_context
from .loader import DEFAULT_PATTERNS, DEFAULT_EXCLUDES


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Create an evidence-backed long-context agent brief.")
    parser.add_argument("path", help="File or directory to scan")
    parser.add_argument("--goal", required=True, help="Task goal for ranking context")
    parser.add_argument("--out", help="Markdown output path")
    parser.add_argument("--json-out", help="JSON manifest output path")
    parser.add_argument("--max-chunks", type=int, default=8)
    parser.add_argument("--chunk-size", type=int, default=180)
    parser.add_argument("--include", action="append", default=[])
    parser.add_argument("--exclude", action="append", default=[])
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    includes = tuple(args.include) if args.include else DEFAULT_PATTERNS
    excludes = DEFAULT_EXCLUDES + tuple(args.exclude)
    result = forge_context(args.path, args.goal, args.max_chunks, args.chunk_size, includes, excludes)

    if args.out:
        Path(args.out).parent.mkdir(parents=True, exist_ok=True)
        Path(args.out).write_text(result.markdown, encoding="utf-8")
    else:
        print(result.markdown)

    if args.json_out:
        Path(args.json_out).parent.mkdir(parents=True, exist_ok=True)
        Path(args.json_out).write_text(json.dumps(result.to_dict(), ensure_ascii=False, indent=2), encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
