"""Utility functions for translating text with googletrans."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Optional, Tuple

from googletrans import LANGCODES, LANGUAGES, Translator


_translator = Translator()

LANG_CODE_TO_NAME = {code.lower(): name for code, name in LANGUAGES.items()}
LANG_NAME_TO_CODE = {name.lower(): code for name, code in LANGCODES.items()}


def _normalize(term: str) -> str:
    return term.strip().lower()


def _language_code(lang: str) -> str:
    key = _normalize(lang)
    if key in LANG_NAME_TO_CODE:
        return LANG_NAME_TO_CODE[key]
    if key in LANG_CODE_TO_NAME:
        return key
    raise ValueError(f"Unsupported language: {lang}")


def TransLate(text: str, lang: str) -> str:
    if not text.strip():
        return "Error: provide text to translate."
    try:
        target_code = _language_code(lang)
    except ValueError as exc:
        return f"Error: {exc}"
    try:
        translated = _translator.translate(text, dest=target_code)
        return translated.text
    except Exception as exc:  # pragma: no cover - network/remote errors
        return f"Error: translation failed ({exc})"


@dataclass
class DetectionResult:
    language: str
    confidence: Optional[float]


def LangDetect(text: str) -> DetectionResult:
    if not text.strip():
        raise ValueError("Empty text cannot be detected.")
    detection = _translator.detect(text)
    language_name = LANG_CODE_TO_NAME.get(detection.lang, detection.lang)
    return DetectionResult(language=language_name.title(), confidence=detection.confidence)


def CodeLang(lang: str) -> str:
    key = _normalize(lang)
    if key in LANG_NAME_TO_CODE:
        return LANG_NAME_TO_CODE[key]
    if key in LANG_CODE_TO_NAME:
        language_name = LANG_CODE_TO_NAME[key]
        return language_name.title()
    raise ValueError(f"Unknown language identifier: {lang}")

