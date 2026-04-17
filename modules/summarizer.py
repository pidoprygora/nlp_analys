"""Extractive summarization based on sentence scoring."""

from __future__ import annotations

import re
from collections import Counter

from modules.preprocessing import detect_text_language, remove_stopwords, tokenize_text


def _sentence_tokens(sentence: str) -> list[str]:
    """Tokenize and normalize sentence tokens for scoring."""
    language = detect_text_language(sentence)
    raw_tokens = tokenize_text(sentence.lower())
    # Keep alphanumeric tokens in any script (Latin, Cyrillic, etc.).
    alnum_tokens = [token for token in raw_tokens if token.isalnum()]
    return remove_stopwords(alnum_tokens, language=language)


def extractive_summary(text: str, sentences: list[str], top_n: int = 3) -> list[str]:
    """
    Rank sentences with a frequency-based score and return top-N.

    Args:
        text: Original input text.
        sentences: Pre-segmented input sentences.
        top_n: Number of summary sentences to return.
    """
    if not text.strip():
        return []
    if not sentences:
        return []

    document_tokens = _sentence_tokens(text)
    if not document_tokens:
        # Fallback when all tokens are removed; return first N sentences.
        return sentences[:max(1, top_n)]

    token_freq = Counter(document_tokens)
    if not token_freq:
        return sentences[:max(1, top_n)]

    max_freq = max(token_freq.values())
    normalized_freq = {token: freq / max_freq for token, freq in token_freq.items()}

    sentence_scores: list[tuple[int, float]] = []
    for idx, sentence in enumerate(sentences):
        tokens = _sentence_tokens(sentence)
        if not tokens:
            continue
        score = sum(normalized_freq.get(token, 0.0) for token in tokens) / len(tokens)
        sentence_scores.append((idx, score))

    if not sentence_scores:
        return sentences[:max(1, top_n)]

    top_n = max(1, min(top_n, len(sentences)))
    top_ranked = sorted(sentence_scores, key=lambda item: item[1], reverse=True)[:top_n]
    top_indices = sorted(idx for idx, _ in top_ranked)
    return [sentences[i] for i in top_indices]
