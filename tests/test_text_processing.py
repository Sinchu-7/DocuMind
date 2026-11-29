import pytest
from backend.services.text_processing import clean_text, chunk_text

def test_clean_text():
    raw = "   This   is   a   test\n\nstring   with   extra   spaces.   "
    expected = "This is a test string with extra spaces."
    assert clean_text(raw) == expected

def test_chunk_text_basic():
    text = "abcdefghijklmnopqrstuvwxyz"
    # chunk size 10, overlap 2 -> expected chunks: 0-10, 8-18, 16-26
    chunks = chunk_text(text, chunk_size=10, overlap=2)
    assert chunks == ["abcdefghij", "ijklmnopqr", "qrstuvwxyz"]

def test_chunk_text_invalid_parameters():
    with pytest.raises(ValueError):
        chunk_text("abc", chunk_size=5, overlap=5)
