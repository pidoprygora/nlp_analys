"""Simple web frontend for the modular NLP pipeline."""

from __future__ import annotations

from collections import Counter

from flask import Flask, render_template, request

from config import (
    DEFAULT_SUMMARY_SENTENCES,
    EXAMPLE_INPUT_PATH,
)
from modules.loader import load_text_from_file, load_text_from_string
from modules.morphology import analyze_morphology
from modules.preprocessing import preprocess_text
from modules.sentiment import analyze_sentiment
from modules.summarizer import extractive_summary
from modules.syntax import analyze_dependencies, dependency_tree_lines

app = Flask(__name__)


def localize_sentiment_label(label: str) -> str:
    """Translate sentiment label to Ukrainian."""
    mapping = {
        "strong_positive": "сильно позитивний",
        "positive":        "позитивний",
        "neutral":         "нейтральний",
        "negative":        "негативний",
        "strong_negative": "сильно негативний",
        "mixed":           "змішаний",
        "ironic":          "іронічний",
    }
    return mapping.get(label.lower(), "невідомо")


def _top_words(
    morphology: list[dict[str, str]],
    pos_tags: set[str],
    top_n: int,
) -> list[str]:
    """Return the most frequent lemmas for the given POS tags."""
    freq: Counter[str] = Counter()
    for item in morphology:
        if item.get("upos") in pos_tags:
            lemma = item.get("lemma", "").strip().lower()
            if lemma and lemma.isalpha() and len(lemma) > 2:
                freq[lemma] += 1
    return [word for word, _ in freq.most_common(top_n)]


def build_conclusion(result: dict[str, object]) -> str:
    """
    Generate a short Ukrainian conclusion derived from the actual text content.

    Uses:
    - Top nouns/proper nouns as the topic of the text.
    - Top verbs as the main actions described.
    - First extractive summary sentence as the key idea.
    - Sentiment for the overall tone.
    """
    sentiment = result.get("sentiment", {})
    if not isinstance(sentiment, dict):
        return "Аналіз завершено, але не вдалося сформувати висновок."

    morphology = result.get("morphology", [])
    summary    = result.get("summary", [])

    if not isinstance(morphology, list):
        morphology = []
    if not isinstance(summary, list):
        summary = []

    sentiment_label = localize_sentiment_label(str(sentiment.get("label", "neutral")))
    score           = float(sentiment.get("score", 0.0))

    # --- key topics (nouns + proper nouns) ---
    topics = _top_words(morphology, {"NOUN", "PROPN"}, top_n=4)
    # --- main actions (verbs) ---
    actions = _top_words(morphology, {"VERB"}, top_n=3)

    parts: list[str] = []

    # Topic sentence
    if topics:
        topic_str = ", ".join(f'"{w}"' for w in topics)
        parts.append(f"Текст присвячений темі, пов'язаній із такими поняттями: {topic_str}.")

    # Action sentence
    if actions:
        action_str = ", ".join(f'"{w}"' for w in actions)
        parts.append(f"Основні дії або процеси, що описуються: {action_str}.")

    # First summary sentence as the key idea
    if summary:
        parts.append(f"Ключова думка тексту: «{summary[0].strip()}»")

    # Sentiment
    parts.append(
        f"Загальна тональність тексту — {sentiment_label} "
        f"(оцінка: {score:.2f})."
    )

    return "  ".join(parts) if parts else "Аналіз завершено."


def run_pipeline(text: str, summary_sentences: int) -> dict[str, object]:
    """Run NLP pipeline and return structured results for UI."""
    preprocessing_result = preprocess_text(text)
    morph_result = analyze_morphology(text)
    dependencies = analyze_dependencies(text)
    tree_lines = dependency_tree_lines(text)

    sentiment_result = analyze_sentiment(text)
    summary = extractive_summary(
        text=text,
        sentences=preprocessing_result["sentences"],
        top_n=max(1, summary_sentences),
    )

    return {
        "language": preprocessing_result["language"],
        "tokens": preprocessing_result["tokens"],
        "filtered_tokens": preprocessing_result["filtered_tokens"],
        "morphology": morph_result,
        "dependencies": dependencies,
        "tree_lines": tree_lines,
        "sentiment": sentiment_result,
        "sentiment_label_uk": localize_sentiment_label(str(sentiment_result.get("label", ""))),
        "summary": summary,
        "conclusion_uk": "",
    }


@app.route("/", methods=["GET", "POST"])
def index() -> str:
    """Render form and analysis results."""
    text_value = ""
    summary_sentences = DEFAULT_SUMMARY_SENTENCES
    use_example = False
    result: dict[str, object] | None = None
    error = ""

    if request.method == "POST":
        text_value = request.form.get("text", "").strip()
        summary_raw = request.form.get("summary_sentences", str(DEFAULT_SUMMARY_SENTENCES)).strip()
        use_example = request.form.get("use_example") == "on"

        try:
            summary_sentences = max(1, int(summary_raw))
        except ValueError:
            summary_sentences = DEFAULT_SUMMARY_SENTENCES

        try:
            if use_example and not text_value:
                text_value = load_text_from_file(EXAMPLE_INPUT_PATH)
            source_text = load_text_from_string(text_value)
            result = run_pipeline(source_text, summary_sentences)
            result["conclusion_uk"] = build_conclusion(result)
        except Exception as exc:
            error = str(exc)

    return render_template(
        "index.html",
        text_value=text_value,
        summary_sentences=summary_sentences,
        use_example=use_example,
        result=result,
        error=error,
    )


if __name__ == "__main__":
    app.run(debug=True, use_reloader=False)
