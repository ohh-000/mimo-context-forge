from pathlib import Path
from mimo_context_forge import forge_context


def test_forge_context_ranks_relevant_file(tmp_path: Path):
    (tmp_path / "roadmap.md").write_text("MiMo V2.5 long context agent roadmap and provider adapter", encoding="utf-8")
    (tmp_path / "notes.txt").write_text("Unrelated grocery list", encoding="utf-8")

    result = forge_context(str(tmp_path), goal="MiMo agent long context roadmap", max_chunks=2, chunk_size=20)

    assert result.chunks
    assert result.chunks[0].source == "roadmap.md"
    assert "MiMo Context Forge Brief" in result.markdown
    assert result.to_dict()["chunks"][0]["id"].startswith("ctx-")


def test_cli_json_shape(tmp_path: Path):
    (tmp_path / "spec.md").write_text("agent workflow context citations", encoding="utf-8")
    result = forge_context(str(tmp_path), goal="agent citations")
    data = result.to_dict()
    assert data["goal"] == "agent citations"
    assert isinstance(data["chunks"], list)
