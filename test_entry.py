from pathlib import Path

from main import ENTRY


def test_entry_is_one_sentence_within_limit():
    assert 1 <= len(ENTRY) <= 200
    assert ENTRY.endswith(".")
    assert ENTRY.count(".") == 1
    assert "!" not in ENTRY and "?" not in ENTRY


def test_entry_txt_matches():
    text = Path(__file__).with_name("entry.txt").read_text(encoding="utf-8").strip()
    assert text == ENTRY
