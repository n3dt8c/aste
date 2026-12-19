from aste import __version__
from aste.cli import main


def test_version_flag_prints_version(capsys):
    assert main(["--version"]) == 0
    assert __version__ in capsys.readouterr().out
