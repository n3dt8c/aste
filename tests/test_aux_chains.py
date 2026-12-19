from aste.checks.aux_chains import check


def test_flags_aux_chain():
    assert len(check("Die Datei hätte gemacht werden können.")) == 1


def test_ignores_simple_sentence():
    assert check("Die Datei wurde gemacht.") == []
