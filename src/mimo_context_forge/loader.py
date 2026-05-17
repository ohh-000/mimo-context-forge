from __future__ import annotations

from pathlib import Path
from fnmatch import fnmatch
from .models import SourceDocument

DEFAULT_PATTERNS = ("*.md", "*.txt", "*.json", "*.yaml", "*.yml", "*.py", "*.js", "*.ts", "*.html")
DEFAULT_EXCLUDES = (".git/*", "node_modules/*", ".venv/*", "dist/*", "build/*", "__pycache__/*")


def should_include(path: Path, root: Path, includes: tuple[str, ...], excludes: tuple[str, ...]) -> bool:
    rel = path.relative_to(root).as_posix()
    if any(fnmatch(rel, pattern) for pattern in excludes):
        return False
    return any(fnmatch(path.name, pattern) or fnmatch(rel, pattern) for pattern in includes)


def load_documents(path: str | Path, includes: tuple[str, ...] = DEFAULT_PATTERNS, excludes: tuple[str, ...] = DEFAULT_EXCLUDES) -> list[SourceDocument]:
    root = Path(path).resolve()
    if root.is_file():
        files = [root]
        base = root.parent
    else:
        files = sorted(p for p in root.rglob("*") if p.is_file())
        base = root

    docs: list[SourceDocument] = []
    for file in files:
        if not should_include(file, base, includes, excludes):
            continue
        try:
            text = file.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        if text.strip():
            docs.append(SourceDocument(path=file.relative_to(base), text=text))
    return docs
