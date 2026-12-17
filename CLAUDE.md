# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this app does

A FastAPI web app that generates attendance-list PDFs ("listy obecności") for
Kolektyw Pomysłów community activities in Wrocław. A user pastes participant names into an
HTML form; the server renders a branded PDF (header/footer images, DejaVu font for Polish
characters) and returns it as a download. UI text and PDF content are in Polish.

## Commands

No database or external services are required.

```shell
# Set up env
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt

# Run the app (serves on http://localhost:8000) -- from the repo root
fastapi dev app/main.py     # or: fastapi run app/main.py

# Generate a sample PDF without running the server (fast sanity check of PDF code)
python3 test_create_pdf_local.py   # writes tmp/sample_lista_dorosli.pdf
```

There is no test framework, linter, or build step configured. `test_create_pdf_local.py`
is a standalone script, not a pytest suite.

## Architecture

- [app/main.py](app/main.py) — the FastAPI app. Routes: `GET /` serves
  [html/form.html](html/form.html); `GET /kolektyw2.png` serves the form logo;
  `POST /submit` reads form fields, picks a generator based on `dropdown_choice`, and
  returns the PDF via `FileResponse`.
- [app/pdf_generation.py](app/pdf_generation.py) — `DorosliPDF` (fpdf2 subclass) defines
  header/footer; `create_pdf_dorosli(...)` builds the table (one row per input line) and
  writes the file. **The `list1`/`list4` and fallback `dropdown_choice` branches all call
  the same `create_pdf_dorosli`** — the children's-list variant is not yet differentiated.

### Working-directory and asset gotcha

PDF image assets (`kolektyw2.png`, `cal.png`, `wroclaw_footer.png`) and `DejaVuSans.ttf`
are referenced by **relative path** in `pdf_generation.py`, so PDF generation only works
when the process CWD is the repo root. The local test script `os.chdir`s to the root
before generating. Keep this in mind if you move code.
