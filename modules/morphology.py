"""Morphological analysis utilities powered by Stanza (Ukrainian model)."""

from __future__ import annotations

import os
from functools import lru_cache

import stanza

POS_LABELS_UK: dict[str, str] = {
    "NOUN": "іменник",
    "VERB": "дієслово",
    "ADJ": "прикметник",
    "ADV": "прислівник",
    "PRON": "займенник",
    "ADP": "прийменник",
    "CCONJ": "сурядний сполучник",
    "SCONJ": "підрядний сполучник",
    "PART": "частка",
    "INTJ": "вигук",
    "DET": "означник",
    "NUM": "числівник",
    "PROPN": "власна назва",
    "PUNCT": "пунктуація",
    "AUX": "допоміжне дієслово",
    "X": "інше",
}


@lru_cache(maxsize=1)
def get_stanza_pipeline() -> stanza.Pipeline:
    """
    Load and cache the Stanza Ukrainian pipeline.

    Downloads the model automatically on first run if it is not present.
    """
    try:
        return stanza.Pipeline(
            lang="uk",
            processors="tokenize,pos,lemma,depparse",
            download_method=None,
            verbose=False,
        )
    except Exception:
        stanza.download("uk", verbose=False)
        return stanza.Pipeline(
            lang="uk",
            processors="tokenize,pos,lemma,depparse",
            download_method=None,
            verbose=False,
        )


def localize_pos(pos_tag: str) -> str:
    """Translate a Universal POS tag to its Ukrainian name."""
    return POS_LABELS_UK.get(pos_tag, "невідомо")


def analyze_morphology(text: str) -> list[dict[str, str]]:
    """
    Виконує морфологічний аналіз тексту за допомогою Stanza (модель uk).

    Для кожного токена повертаються:
        - token  : слово у тексті
        - lemma  : початкова форма
        - upos   : універсальний POS-тег
        - pos_ua : назва частини мови українською
        - feats  : морфологічні ознаки
    """
    nlp = get_stanza_pipeline()
    doc = nlp(text)
    results: list[dict[str, str]] = []

    for sentence in doc.sentences:
        for word in sentence.words:
            results.append(
                {
                    "token": word.text,
                    "lemma": word.lemma or word.text,
                    "upos": word.upos or "_",
                    "pos_ua": localize_pos(word.upos or ""),
                    "feats": word.feats or "_",
                }
            )
    return results


def format_morphology_table(analysis: list[dict[str, str]]) -> str:
    """
    Повертає текстову таблицю з результатами морфологічного аналізу.

    Колонки: Токен | Лема | POS | Частина мови | Ознаки
    """
    headers = ["Токен", "Лема", "POS", "Частина мови", "Ознаки"]
    rows = [
        [
            item.get("token", ""),
            item.get("lemma", ""),
            item.get("upos", ""),
            item.get("pos_ua", ""),
            item.get("feats", ""),
        ]
        for item in analysis
    ]

    col_widths = [len(h) for h in headers]
    for row in rows:
        for i, cell in enumerate(row):
            col_widths[i] = max(col_widths[i], len(str(cell)))

    def fmt_row(cells: list[str]) -> str:
        return " | ".join(str(c).ljust(col_widths[i]) for i, c in enumerate(cells))

    separator = "-+-".join("-" * w for w in col_widths)
    lines = [fmt_row(headers), separator]
    lines.extend(fmt_row(row) for row in rows)
    return "\n".join(lines)


if __name__ == "__main__":
    sample = (
        "Сучасні мовні моделі швидко розвиваються і активно використовуються в різних сферах."
    )
    print(f"Текст: {sample}\n")
    result = analyze_morphology(sample)
    print(format_morphology_table(result))
