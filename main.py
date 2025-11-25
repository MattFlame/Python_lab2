from __future__ import annotations

from translator import CodeLang, LangDetect, TransLate


def run_cli() -> None:
    print("Google Translate CLI")
    text = input("Enter text to translate: ").strip()
    target = input("Enter target language (name or code): ").strip()

    detection = None
    if text:
        try:
            detection = LangDetect(text)
        except ValueError as err:
            print(f"Detection error: {err}")
        else:
            confidence = detection.confidence
            if confidence is None:
                print(f"Detected language: {detection.language} (confidence unavailable)")
            else:
                print(f"Detected language: {detection.language} (confidence {confidence:.2f})")

    translation = TransLate(text, target)
    print(f"Translation: {translation}")

    try:
        lang_info = CodeLang(target)
        print(f"Normalized language info: {lang_info}")
    except ValueError as err:
        print(f"Language info error: {err}")


if __name__ == "__main__":
    run_cli()

