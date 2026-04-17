# Modular NLP System

A full Python project for multi-stage natural language processing with a clean, extensible module-based architecture.

## Features

- Text loading and validation (file or direct string input)
- Text preprocessing:
  - cleaning
  - sentence segmentation
  - tokenization
  - stopword removal
- Morphological analysis (lemma, POS, morphology) via spaCy
- Syntactic dependency parsing with readable tree output
- Sentiment analysis:
  - lexicon-based
  - optional transformer-based (automatic fallback supported)
- Extractive summarization (frequency-based sentence ranking)
- Simple CLI and basic error handling
- Lightweight web frontend (Flask)

## Project Structure

```text
project_nlp/
├── main.py
├── config.py
├── requirements.txt
├── README.md
├── app.py
├── example_input.txt
├── templates/
│   └── index.html
└── modules/
    ├── loader.py
    ├── preprocessing.py
    ├── morphology.py
    ├── syntax.py
    ├── sentiment.py
    ├── summarizer.py
    └── output.py
```

## Installation

1. Create and activate a virtual environment (recommended):

```bash
python -m venv .venv
.venv\Scripts\activate
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Download spaCy English model:

```bash
python -m spacy download en_core_web_sm
```

## Usage

Run with direct text:

```bash
python main.py --text "Natural language processing enables computers to understand human language."
```

Run with a file:

```bash
python main.py --file input.txt
```

Run with bundled example:

```bash
python main.py --use-example
```

Choose sentiment method:

```bash
python main.py --use-example --sentiment-method lexicon
python main.py --use-example --sentiment-method ml
python main.py --use-example --sentiment-method auto
```

Set summary sentence count:

```bash
python main.py --use-example --summary-sentences 2
```

Show help:

```bash
python main.py -h
```

Run web interface:

```bash
python app.py
```

Then open `http://127.0.0.1:5000` in your browser.

## Notes

- The `ml` sentiment method requires `transformers` and `torch`.
- The `auto` sentiment mode tries ML first and falls back to lexicon if ML is unavailable.
- NLTK resources are downloaded automatically when needed.
