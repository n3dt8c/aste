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
