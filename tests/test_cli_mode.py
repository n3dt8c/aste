from aste.cli import main


def test_mode_prints_block(capsys):
    assert main(["mode"]) == 0
    assert "Ein Wort, eine Bedeutung." in capsys.readouterr().out


def test_mode_install_writes_agents_md(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    assert main(["mode", "--install"]) == 0
    assert (tmp_path / "AGENTS.md").exists()


def test_mode_skill_writes_skill_file(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    assert main(["mode", "--skill"]) == 0
    assert (tmp_path / "skills" / "aste" / "SKILL.md").exists()
