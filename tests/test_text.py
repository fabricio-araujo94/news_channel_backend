import pytest
from utils.text import clean_summary


def test_clean_summary_empty_and_none():
    assert clean_summary("") == ""
    assert clean_summary(None) == ""


def test_clean_summary_strips_html_and_normalizes_whitespace():
    raw_html = "<p>This is a <b>bold</b> statement with   extra   spaces.</p>"
    cleaned = clean_summary(raw_html)
    assert cleaned == "This is a bold statement with extra spaces."


def test_clean_summary_truncates_at_word_boundary():
    long_text = "word " * 100  # 500 characters
    cleaned = clean_summary(long_text, max_length=50)
    assert len(cleaned) <= 53  # text + "..."
    assert cleaned.endswith("...")


def test_clean_summary_escapes_special_characters():
    raw_html = "<p>Prices < $100 & quality > average</p>"
    cleaned = clean_summary(raw_html)
    assert "&lt;" in cleaned
    assert "&gt;" in cleaned
    assert "&amp;" in cleaned
