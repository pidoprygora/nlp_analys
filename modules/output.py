"""Formatting and printing utilities for pipeline output."""

from __future__ import annotations

from typing import Any


def _ukrainian_sentiment_label(label: str) -> str:
    mapping = {
        "strong_positive": "сильно позитивна",
        "positive":        "позитивна",
        "neutral":         "нейтральна",
        "negative":        "негативна",
        "strong_negative": "сильно негативна",
        "mixed":           "змішана",
        "ironic":          "іронічна / саркастична",
    }
    return mapping.get(label.lower(), "невідомо")


def _ukrainian_sentiment_method(method: str) -> str:
    mapping = {
        "lexicon": "лексичний",
    }
    return mapping.get(method.lower(), "невідомий")


def _print_section(title: str) -> None:
    print(f"\n{'=' * 10} {title} {'=' * 10}")


def print_preprocessing(tokens: list[str], filtered_tokens: list[str]) -> None:
    """Print token-level preprocessing results."""
    _print_section("ТОКЕНИ")
    print(", ".join(tokens) if tokens else "Токени не знайдено.")

    _print_section("ТОКЕНИ БЕЗ СТОП-СЛІВ")
    print(", ".join(filtered_tokens) if filtered_tokens else "Токени після фільтрації не знайдено.")


def print_morphology(morph_results: list[dict[str, str]]) -> None:
    """Print morphology as token / lemma / POS / Ukrainian name / morph features."""
    _print_section("МОРФОЛОГІЯ")
    if not morph_results:
        print("Немає даних морфологічного аналізу.")
        return

    print(f"{'ТОКЕН':<15}{'ЛЕМА':<15}{'POS':<10}{'ЧАСТИНА МОВИ':<24}ОЗНАКИ")
    print("-" * 100)
    for item in morph_results:
        print(
            f"{item['token']:<15}{item['lemma']:<15}{item.get('upos', '_'):<10}"
            f"{item.get('pos_ua', 'невідомо'):<24}{item.get('feats', '_')}"
        )


def print_dependencies(dependencies: list[dict[str, str]], tree_lines: list[str]) -> None:
    """Print dependency relations and a readable parse tree."""
    _print_section("СИНТАКСИЧНІ ЗАЛЕЖНОСТІ")
    if not dependencies:
        print("Немає даних синтаксичного аналізу.")
    else:
        print(f"{'ТОКЕН':<15}{'РОЛЬ У РЕЧЕННІ':<26}{'ГОЛОВА':<15}{'ЧАСТИНА МОВИ ГОЛОВИ':<24}НАЩАДКИ")
        print("-" * 130)
        for dep in dependencies:
            print(
                f"{dep['token']:<15}{dep.get('dep_uk', 'інша синтаксична роль'):<26}"
                f"{dep['head']:<15}{dep.get('head_pos_uk', 'невідомо'):<24}"
                f"{dep['children']}"
            )

    _print_section("ЗРОЗУМІЛЕ ДЕРЕВО ЗАЛЕЖНОСТЕЙ")
    print("\n".join(tree_lines) if tree_lines else "Немає даних дерева залежностей.")


def print_sentiment(sentiment_result: dict[str, Any]) -> None:
    """Print sentiment label, score, counts and intensity."""
    _print_section("ТОНАЛЬНІСТЬ")
    label     = str(sentiment_result.get("label", "невідомо"))
    score     = sentiment_result.get("score", 0.0)
    method    = str(sentiment_result.get("method", "невідомо"))
    pos_count = sentiment_result.get("positive_count", "—")
    neg_count = sentiment_result.get("negative_count", "—")
    intensity = sentiment_result.get("intensity", "—")
    intensity_map = {"low": "низька", "medium": "середня", "high": "висока"}
    print(f"Метод:              {_ukrainian_sentiment_method(method)}")
    print(f"Мітка:              {_ukrainian_sentiment_label(label)}")
    print(f"Оцінка:             {score}")
    print(f"Позитивних слів:    {pos_count}")
    print(f"Негативних слів:    {neg_count}")
    print(f"Інтенсивність:      {intensity_map.get(str(intensity), str(intensity))}")


def print_summary(summary_sentences: list[str]) -> None:
    """Print extractive summary sentences."""
    _print_section("ПІДСУМОК")
    if not summary_sentences:
        print("Не вдалося сформувати підсумок.")
        return

    for idx, sentence in enumerate(summary_sentences, start=1):
        print(f"{idx}. {sentence}")
