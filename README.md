## Translator Utility

Steps to run locally:

1. Activate the virtual environment `Melnychenko`:
   - PowerShell: `.\Melnychenko\Scripts\Activate.ps1`
   - cmd: `Melnychenko\Scripts\activate.bat`
2. Install dependencies (already installed for this repo) with `pip install -r requirements.txt`.
3. Run the CLI tool: `python main.py`.

The script will request a text to translate and a destination language (name or ISO-639 code). It prints the detected source language, the translated text, and normalized language info (code or name via `CodeLang`).

### Functions

- `TransLate(str, lang)` – returns translated text using googletrans or a textual error message.
- `LangDetect(txt)` – returns a `DetectionResult` containing language name and confidence.
- `CodeLang(lang)` – returns the ISO code when provided a language name, or the language name when given a code.

## Docker environment

1. Build the image (Python 3.12, googletrans==3.1.0a0): `docker build -t melnychenko_t .`
2. Run the container interactively, mounting no volumes is necessary: `docker run -it --name melnychenko_t melnychenko_t`.
3. The program inside the container lives in `/Melnychenko` (folder required by the spec) and executes `python main.py` by default (defined in the Dockerfile).

Use `docker rm melnychenko_t` after you finish testing and `docker rmi melnychenko_t` to remove the image if desired.

