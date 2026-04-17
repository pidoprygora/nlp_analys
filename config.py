"""Configuration constants for the NLP pipeline project."""

from __future__ import annotations

from pathlib import Path


# Base project paths
PROJECT_ROOT = Path(__file__).resolve().parent
EXAMPLE_INPUT_PATH = PROJECT_ROOT / "example_input.txt"


# NLP resources
NLTK_PACKAGES = ("punkt", "stopwords")


# Default pipeline behavior
DEFAULT_SUMMARY_SENTENCES = 3


# Lexicon sentiment configuration
# Ukrainian lemmas + English words for mixed-language support
LEXICON_POSITIVE_WORDS = {
    # --- Ukrainian ---
    "добрий", "чудовий", "відмінний", "прекрасний", "чарівний",
    "прогресивний", "успішний", "ефективний", "корисний", "цінний",
    "приємний", "радісний", "щасливий", "позитивний", "надійний",
    "інноваційний", "продуктивний", "творчий", "сильний", "яскравий",
    "видатний", "блискучий", "бездоганний", "неймовірний", "вражаючий",
    "геніальний", "талановитий", "розумний", "сміливий", "щедрий",
    "мирний", "дружній", "відважний", "відданий", "справедливий",
    "успіх", "перемога", "досягнення", "розвиток", "прогрес",
    "покращення", "зростання", "підтримка", "радість", "любов",
    "щастя", "краса", "гордість", "безпека", "комфорт",
    "свобода", "мир", "злагода", "довіра", "надія",
    "здоров'я", "добробут", "процвітання", "перевага", "сила",
    # --- English ---
    "amazing", "awesome", "beautiful", "beneficial", "best",
    "brilliant", "calm", "delightful", "effective", "excellent",
    "fantastic", "good", "great", "happy", "helpful",
    "impressive", "innovative", "love", "outstanding", "positive",
    "productive", "reliable", "satisfying", "smooth", "strong",
    "success", "useful", "valuable", "wonderful",
}

LEXICON_NEGATIVE_WORDS = {
    # --- Ukrainian ---
    "поганий", "жахливий", "страшний", "негативний", "небезпечний",
    "шкідливий", "слабкий", "застарілий", "невдалий", "руйнівний",
    "болючий", "сумний", "нещасний", "злий", "ворожий",
    "агресивний", "жорстокий", "брехливий", "підлий", "жадібний",
    "несправедливий", "корумпований", "кризовий", "тривожний", "похмурий",
    "проблема", "помилка", "збій", "криза", "загроза",
    "небезпека", "ризик", "провал", "невдача", "занепад",
    "руйнування", "знищення", "катастрофа", "страх", "біль",
    "горе", "ненависть", "злість", "розчарування", "депресія",
    "насильство", "конфлікт", "війна", "смерть", "втрата",
    "брехня", "корупція", "несправедливість", "бідність", "хвороба",
    # --- English ---
    "awful", "bad", "boring", "broken", "chaotic",
    "confusing", "damage", "disappointing", "error", "fail",
    "frustrating", "hate", "horrible", "issue", "laggy",
    "messy", "negative", "poor", "problem", "risky",
    "sad", "slow", "terrible", "ugly", "unhappy",
    "unreliable", "useless", "weak", "worst",
}
