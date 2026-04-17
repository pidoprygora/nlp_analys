"""Text preprocessing: cleaning, segmentation, tokenization, stopword filtering."""

from __future__ import annotations

import re
import string
from typing import Any

import nltk
from nltk.corpus import stopwords
from nltk.tokenize import sent_tokenize, word_tokenize

from config import NLTK_PACKAGES


def ensure_nltk_resources() -> None:
    """Download required NLTK resources if they are missing."""
    for package in NLTK_PACKAGES:
        try:
            nltk.data.find(f"tokenizers/{package}" if package == "punkt" else f"corpora/{package}")
        except LookupError:
            nltk.download(package, quiet=True)
    # Newer NLTK builds may require punkt_tab explicitly.
    try:
        nltk.data.find("tokenizers/punkt_tab")
    except LookupError:
        nltk.download("punkt_tab", quiet=True)


def clean_text(text: str) -> str:
    """
    Normalize text by lowercasing and removing punctuation.

    Keeps numbers and letters while replacing punctuation with spaces.
    """
    text_lower = text.lower()
    no_punct = text_lower.translate(str.maketrans(string.punctuation, " " * len(string.punctuation)))
    # Collapse multiple whitespace chars into one for cleaner downstream processing.
    return re.sub(r"\s+", " ", no_punct).strip()


def detect_text_language(text: str) -> str:
    """Detect basic text language between Ukrainian and English."""
    if re.search(r"[А-Яа-яІіЇїЄєҐґ]", text):
        return "ukrainian"
    return "english"


def sentence_segmentation(text: str) -> list[str]:
    """Split text into sentences."""
    ensure_nltk_resources()
    language = detect_text_language(text)
    try:
        return sent_tokenize(text, language=language)
    except LookupError:
        return sent_tokenize(text)


def tokenize_text(text: str) -> list[str]:
    """Tokenize text into word-level tokens."""
    ensure_nltk_resources()
    return word_tokenize(text)


def remove_stopwords(tokens: list[str], language: str = "english") -> list[str]:
    """Filter stopwords from a token list."""
    ensure_nltk_resources()
    try:
        stop_words = set(stopwords.words(language))
    except OSError:
        stop_words = set(stopwords.words("english"))
    return [token for token in tokens if token.lower() not in stop_words and token.strip()]


def preprocess_text(text: str) -> dict[str, Any]:
    """
    Execute full preprocessing pipeline and return intermediate results.

    Returns:
        Dictionary containing cleaned_text, sentences, tokens, filtered_tokens.
    """
    cleaned_text = clean_text(text)
    sentences = sentence_segmentation(text)
    language = detect_text_language(text)
    tokens = tokenize_text(cleaned_text)
    filtered_tokens = remove_stopwords(tokens, language=language)

    return {
        "cleaned_text": cleaned_text,
        "language": language,
        "sentences": sentences,
        "tokens": tokens,
        "filtered_tokens": filtered_tokens,
    }
