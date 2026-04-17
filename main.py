"""CLI entry point for modular multi-stage NLP analysis."""

from __future__ import annotations

import argparse
import sys

from config import DEFAULT_SUMMARY_SENTENCES, EXAMPLE_INPUT_PATH
from modules.loader import load_text_from_file, load_text_from_string
from modules.morphology import analyze_morphology
from modules.output import (
    print_dependencies,
    print_morphology,
    print_preprocessing,
    print_sentiment,
    print_summary,
)
from modules.preprocessing import preprocess_text
from modules.sentiment import analyze_sentiment
from modules.summarizer import extractive_summary
from modules.syntax import analyze_dependencies, dependency_tree_lines


def build_parser() -> argparse.ArgumentParser:
    """Create and configure command-line arguments."""
    parser = argparse.ArgumentParser(
        description="Модульна NLP-система: препроцесинг, морфологія, синтаксис, тональність і підсумок."
    )
    input_group = parser.add_mutually_exclusive_group(required=False)
    input_group.add_argument("--text", type=str, help="Текст для аналізу.")
    input_group.add_argument("--file", type=str, help="Шлях до текстового файлу для аналізу.")

    parser.add_argument(
        "--summary-sentences",
        type=int,
        default=DEFAULT_SUMMARY_SENTENCES,
        help="Кількість речень у підсумку.",
    )
    parser.add_argument(
        "--use-example",
        action="store_true",
        help="Використати вбудований приклад тексту.",
    )
    return parser


def resolve_input_text(args: argparse.Namespace) -> str:
    """Resolve input source in priority order and return validated text."""
    if args.text:
        return load_text_from_string(args.text)

    if args.file:
        return load_text_from_file(args.file)

    if args.use_example:
        return load_text_from_file(EXAMPLE_INPUT_PATH)

    raise ValueError(
        "Не вказано вхідний текст. Використай --text, --file або --use-example. "
        "Запусти з -h для довідки."
    )


def run_pipeline(text: str, summary_sentences: int) -> None:
    """Run the complete NLP pipeline and print formatted output."""
    preprocessing_result = preprocess_text(text)
    morph_result = analyze_morphology(text)
    dependencies = analyze_dependencies(text)
    tree_lines = dependency_tree_lines(text)
    sentiment_result = analyze_sentiment(text)
    summary = extractive_summary(
        text=text,
        sentences=preprocessing_result["sentences"],
        top_n=summary_sentences,
    )

    print_preprocessing(
        tokens=preprocessing_result["tokens"],
        filtered_tokens=preprocessing_result["filtered_tokens"],
    )
    print_morphology(morph_result)
    print_dependencies(dependencies, tree_lines)
    print_sentiment(sentiment_result)
    print_summary(summary)


def main() -> int:
    """Program entrypoint."""
    parser = build_parser()
    args = parser.parse_args()

    try:
        text = resolve_input_text(args)
        run_pipeline(
            text=text,
            summary_sentences=max(1, args.summary_sentences),
        )
    except Exception as exc:
        print(f"Помилка: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
