# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this app does

A FastAPI web app that generates attendance-list PDFs ("listy obecności") for
Kolektyw Pomysłów community activities in Wrocław. A user pastes participant names into an
HTML form; the server renders a branded PDF (header/footer images, DejaVu font for Polish
characters) and returns it as a download. UI text and PDF content are in Polish.

## Deployment

This app is deployed to **DBOS Cloud** (`kolektyw_pomyslow-dbos-app-starter.cloud.dbos.dev`),
deployed from the `main` branch. DBOS Cloud requires the app to be a DBOS application (a valid
`dbos-config.yaml` plus `DBOS(...)` initialized in code) — its gateway health-checks and routes
traffic to your process via the DBOS admin API, which only comes up if DBOS is actually launched.
**Do not remove the DBOS integration while this app stays on DBOS Cloud** — a plain FastAPI app
with no DBOS SDK initialized will build and start, but the gateway has nothing to route to,
which surfaces as 500 "failed to route request" errors with no application-level logs.

The actual PDF-generation logic is plain synchronous request handling and does not use DBOS
workflows/durability for anything real; the `@DBOS.workflow`/`@DBOS.step` code and the
`/background`, `/last_step` endpoints in `app/main.py` are leftover template demo code, kept
only because DBOS itself needs to stay wired up for Cloud routing to work.

DBOS is pinned in `requirements.txt` (`dbos[otel]==3.0.0`, bumped from a very stale `0.15.0` in
September 2026 — that staleness was the direct cause of a "failed to route request" outage).
**Periodically check for new `dbos` releases** and re-test after bumping — DBOS Python has made
breaking changes across major versions (see https://docs.dbos.dev/python/upgrading), and a version
pinned and forgotten for too long risks the cloud platform's protocol moving on without it again.

## Commands

Local dev needs no Postgres/Docker — DBOS 3.x defaults to a local SQLite system database when
`DBOS_SYSTEM_DATABASE_URL` isn't set.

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

- [app/main.py](app/main.py) — the FastAPI app. `DBOS(config=...)` is constructed at import time;
  `DBOS.launch()`/`DBOS.destroy()` run from the FastAPI `lifespan` (required since DBOS 3.x removed
  the `DBOS(fastapi=app)` constructor shortcut). Routes: `GET /` serves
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
