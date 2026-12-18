import logging
import os
import re
import tempfile
from datetime import datetime

from fastapi import FastAPI, Form
from fastapi.responses import HTMLResponse, FileResponse
from starlette.background import BackgroundTask

from app.pdf_generation import create_pdf_dorosli, create_pdf_dorosli_jednorazowa, create_pdf_lista_gosci

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI()


def generate_pdf_filename(data: str, name: str, dropdown_choice: str) -> str:
    corename = "lista.pdf"
    if dropdown_choice == 'list1':
        corename = "lista_wielorazowa.pdf"
    elif dropdown_choice == 'list2':
        corename = "lista_jednorazowa.pdf"
    elif dropdown_choice == 'list3':
        corename = "lista_gosci.pdf"
    elif dropdown_choice == 'list4':
        corename = "lista_dla_dzieci.pdf"
        # Format the filename
    # Use current date if 'data' is empty
    if not data:
        data = datetime.now().strftime("%Y.%m.%d")
    if name:
        filename = f"{data}_{name}_{corename}"
    else:
        filename = f"{data}_{corename}"
    # Only used as the download name, but strip path separators and control
    # characters so it is always a plain filename (e.g. title "Joga 1/2").
    return re.sub(r'[\\/\x00-\x1f\x7f]', '-', filename)

def sanitize_input(input_data):
    if isinstance(input_data, bytes):  # Check if input is bytes
        input_data = input_data.decode('utf-8', errors='replace')  # Decode to string
    return input_data.encode('utf-8', errors='replace').decode('utf-8')  # Re-encode and decode to ensure UTF-8


@app.get("/")
def readme():
    logger.info("--------------------------- called get")
    with open(os.path.join("html", "form.html")) as file:
        html = file.read()
    return HTMLResponse(html)


# Serves the logo used by form.html. Relative path, so it depends on the process CWD
# being the repo root -- same assumption as the PDF asset loading.
@app.get("/kolektyw2.png")
def logo():
    return FileResponse("kolektyw2.png", media_type="image/png")

@app.post("/submit")
async def submit_form(title: str = Form(...),prowadzacy: str = Form(...),dropdown_choice: str = Form(...), data: str = Form(...),starting_numerro: str = Form("1"),multiline_input: str = Form(...)):
    logger.info("--------------------------- called submit")
    download_name = generate_pdf_filename(data, title,dropdown_choice)
    # Render into a unique temp file (never a user-controlled path) and delete it
    # once the response has been sent, so nothing accumulates on disk.
    fd, file_path = tempfile.mkstemp(suffix=".pdf")
    os.close(fd)
    try:
        if dropdown_choice == 'list1':
            logger.info("--------------------------- first element from dropwon chosen")
            create_pdf_dorosli(title ,prowadzacy, data, multiline_input, file_path)
        elif dropdown_choice == 'list2':
            logger.info("--------------------------- dorosli jednorazowa chosen")
            create_pdf_dorosli_jednorazowa(title ,prowadzacy, data, multiline_input, file_path)
        elif dropdown_choice == 'list3':
            logger.info("lista gosci chosen")
            create_pdf_lista_gosci(data, file_path, starting_numerro)
        elif dropdown_choice == 'list4':
            logger.info("lista gosci chosen")
            create_pdf_dorosli(title ,prowadzacy, data, multiline_input, file_path)
        else:
            logger.info("--------------------------- some another element from dropwon chosen")
            create_pdf_dorosli(title ,prowadzacy, data, multiline_input, file_path)
    except Exception:
        os.remove(file_path)
        raise

    logger.info("-------------------finished submit call")
    return FileResponse(file_path, media_type="application/pdf", filename=download_name,
                        background=BackgroundTask(os.remove, file_path))
