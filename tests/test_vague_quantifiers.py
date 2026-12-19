from aste.checks.vague_quantifiers import check


def test_flags_vague_quantity():
    assert len(check("Einige Dateien fehlen.")) == 1


def test_allows_wie_viele():
    assert check("Wie viele Tests fehlen?") == []
