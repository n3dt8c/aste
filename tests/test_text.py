from aste.lib.text import count_words, line_col, split_sentences, strip_code


def test_strip_code_blanks_fenced_block_but_keeps_lines():
    text = "A\n```python\nprint(';')\n```\nB"
    result = strip_code(text)
    assert ";" not in result
    assert result.count("\n") == text.count("\n")


def test_strip_code_blanks_inline_code():
    assert ";" not in strip_code("Nutze `a; b` hier.")


def test_split_sentences_handles_abbreviation():
    sentences = split_sentences("Das ist z. B. ein Test. Noch ein Satz!")
    assert [s.text for s in sentences] == ["Das ist z. B. ein Test.", "Noch ein Satz!"]


def test_split_sentences_tracks_line():
    sentences = split_sentences("Erster Satz.\nZweiter Satz.")
    assert sentences[1].line == 2


def test_count_words():
    assert count_words("Das ist ein Satz.") == 4


def test_line_col():
    assert line_col("ab\ncd", 3) == (2, 1)
