# Listy obecności generator

A FastAPI app that generates attendance-list PDFs ("listy obecności") for Kolektyw Pomysłów
community activities in Wrocław. Paste participant names into the form and download a
branded PDF.

### Developing Locally

Create a virtual environment and install dependencies:

```shell
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Then start the app (must be run from the repo root -- PDF assets are loaded by relative path):

```shell
fastapi dev app/main.py
```

Visit [`http://localhost:8000`](http://localhost:8000) to see your app!

To generate a sample PDF without running the server:

```shell
python3 test_create_pdf_local.py   # writes tmp/sample_lista_dorosli.pdf
```

### Running in production

```shell
fastapi run app/main.py
```
