import io
import json

from aste.cli import main


class _Tty(io.StringIO):
    def isatty(self) -> bool:
        return True


def test_check_file_with_findings(tmp_path, capsys):
    path = tmp_path / "a.md"
    path.write_text("Ein Satz; zwei Teile.", encoding="utf-8")
    assert main(["check", str(path)]) == 1
    assert "[A8.1]" in capsys.readouterr().out


def test_check_clean_file_exits_zero(tmp_path):
    path = tmp_path / "a.md"
    path.write_text("Ein klarer Satz.", encoding="utf-8")
    assert main(["check", str(path)]) == 0


def test_check_missing_file_exits_two(tmp_path):
    assert main(["check", str(tmp_path / "fehlt.md")]) == 2


def test_check_stdin(monkeypatch, capsys):
    monkeypatch.setattr("sys.stdin", io.StringIO("Ein Satz; zwei Teile."))
    assert main(["check", "-"]) == 1


def test_check_without_args_creates_demo(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    monkeypatch.setattr("sys.stdin", _Tty(""))
    assert main(["check"]) == 1
    assert (tmp_path / "aste-demo.md").exists()


def test_check_without_args_keeps_existing_demo(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    (tmp_path / "aste-demo.md").write_text("Ein klarer Satz.", encoding="utf-8")
    monkeypatch.setattr("sys.stdin", _Tty(""))
    assert main(["check"]) == 0


def test_check_json_output(tmp_path, capsys):
    path = tmp_path / "a.md"
    path.write_text("Ein Satz; zwei Teile.", encoding="utf-8")
    main(["check", str(path), "--json"])
    data = json.loads(capsys.readouterr().out)
    assert data["findings"][0]["rule_id"] == "A8.1"


def test_check_undecodable_file_exits_two(tmp_path, capsys):
    path = tmp_path / "bad.md"
    path.write_bytes(b"\xff\xfe\x00")
    assert main(["check", str(path)]) == 2
    assert "nicht lesbar" in capsys.readouterr().err


def test_lang_flag_selects_profile(tmp_path):
    path = tmp_path / "a.md"
    path.write_text("Das ist eigentlich klar.", encoding="utf-8")
    assert main(["--lang", "en", "check", str(path)]) == 0
    assert main(["--lang", "de", "check", str(path)]) == 1
