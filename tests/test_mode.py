from aste.mode import install, render_mode_block


def test_block_contains_core_rules():
    assert "Ein Wort, eine Bedeutung." in render_mode_block()


def test_install_creates_file(tmp_path):
    target = tmp_path / "AGENTS.md"
    assert install(target, render_mode_block()) is True
    assert "<!-- ASTE:BEGIN -->" in target.read_text(encoding="utf-8")


def test_install_is_idempotent(tmp_path):
    target = tmp_path / "AGENTS.md"
    install(target, render_mode_block())
    first = target.read_text(encoding="utf-8")
    assert install(target, render_mode_block()) is False
    assert target.read_text(encoding="utf-8") == first


def test_install_replaces_existing_block(tmp_path):
    target = tmp_path / "AGENTS.md"
    target.write_text(
        "Vorher\n<!-- ASTE:BEGIN -->\nalt\n<!-- ASTE:END -->\nNachher", encoding="utf-8"
    )
    install(target, render_mode_block())
    content = target.read_text(encoding="utf-8")
    assert "alt" not in content
    assert content.startswith("Vorher")
    assert content.endswith("Nachher")


def test_install_keeps_other_content(tmp_path):
    target = tmp_path / "AGENTS.md"
    target.write_text("# Mein Projekt\n\nWichtig.\n", encoding="utf-8")
    install(target, render_mode_block())
    content = target.read_text(encoding="utf-8")
    assert content.startswith("# Mein Projekt")
    assert "Wichtig." in content


def test_install_with_prefix(tmp_path):
    target = tmp_path / "SKILL.md"
    install(target, render_mode_block(), prefix="---\nname: aste\n---\n")
    assert target.read_text(encoding="utf-8").startswith("---\nname: aste\n---")


def test_install_refuses_unbalanced_begin(tmp_path):
    target = tmp_path / "AGENTS.md"
    original = "A\n<!-- ASTE:BEGIN -->\nWichtig\nB"
    target.write_text(original, encoding="utf-8")
    assert install(target, render_mode_block()) is False
    assert target.read_text(encoding="utf-8") == original


def test_install_refuses_unbalanced_end(tmp_path):
    target = tmp_path / "AGENTS.md"
    original = "A\n<!-- ASTE:END -->\nB"
    target.write_text(original, encoding="utf-8")
    assert install(target, render_mode_block()) is False
    assert target.read_text(encoding="utf-8") == original


def test_install_removes_duplicate_blocks(tmp_path):
    target = tmp_path / "AGENTS.md"
    target.write_text(
        "A\n<!-- ASTE:BEGIN -->\nX\n<!-- ASTE:END -->\nB\n<!-- ASTE:BEGIN -->\nY\n<!-- ASTE:END -->\nC",
        encoding="utf-8",
    )
    install(target, render_mode_block())
    content = target.read_text(encoding="utf-8")
    assert content.count("<!-- ASTE:BEGIN -->") == 1
    assert "X" not in content
    assert "Y" not in content
    assert "A" in content and "B" in content and "C" in content
