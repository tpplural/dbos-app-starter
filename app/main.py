import os
import time
from contextlib import asynccontextmanager
from datetime import datetime

from dbos import DBOS, DBOSConfig, SetWorkflowID
from fastapi import FastAPI, Form
from fastapi.responses import HTMLResponse, FileResponse

from app.pdf_generation import create_pdf_dorosli, create_pdf_dorosli_jednorazowa, create_pdf_lista_gosci

# Welcome to DBOS!
# This is a template application built with DBOS and FastAPI.
# It shows you how to use DBOS to build background tasks that are resilient to any failure.

# DBOS 3.x removed the fastapi=app shortcut on the DBOS() constructor; DBOS is now
# launched/torn down from a FastAPI lifespan instead. See
# https://docs.dbos.dev/python/upgrading#fastapi-and-flask-integrations
config: DBOSConfig = {
    "name": "dbos-app-starter",
    "system_database_url": os.environ.get("DBOS_SYSTEM_DATABASE_URL"),
}
DBOS(config=config)


@asynccontextmanager
async def lifespan(app: FastAPI):
    DBOS.launch()
    try:
        yield
    finally:
        DBOS.destroy()


app = FastAPI(lifespan=lifespan)

steps_event = "steps_event"

# This endpoint uses DBOS to idempotently launch a crashproof background task with N steps.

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
    return filename

def sanitize_input(input_data):
    if isinstance(input_data, bytes):  # Check if input is bytes
        input_data = input_data.decode('utf-8', errors='replace')  # Decode to string
    return input_data.encode('utf-8', errors='replace').decode('utf-8')  # Re-encode and decode to ensure UTF-8

@app.get("/background/{task_id}/{n}")
def launch_background_task(task_id: str, n: int) -> None:
    with SetWorkflowID(task_id):
        DBOS.start_workflow(background_task, n)


# This workflow simulates a background task with N steps.

# DBOS workflows are resilient to any failure--if your program is crashed,
# interrupted, or restarted while running this workflow, the workflow automatically
# resumes from the last completed step.


@DBOS.workflow()
def background_task(n: int) -> None:
    for i in range(1, n + 1):
        background_task_step(i)
        DBOS.set_event(steps_event, i)


@DBOS.step()
def background_task_step(i: int):
    time.sleep(2)
    DBOS.logger.info(f"Completed step {i}!")


# This endpoint retrieves the status of a specific background task.


@app.get("/last_step/{task_id}")
def get_last_completed_step(task_id: str):
    try:
        step = DBOS.get_event(task_id, steps_event)
    except KeyError: # If the task hasn't started yet
        return 0
    return step if step is not None else 0


@app.get("/")
def readme():
    DBOS.logger.info("--------------------------- called get")
    with open(os.path.join("html", "form.html")) as file:
        html = file.read()
    return HTMLResponse(html)


# Serves the logo used by form.html. Relative path, so it depends on the process CWD
# being the repo root -- same assumption as the PDF asset loading.
@app.get("/kolektyw2.png")
def logo():
    return FileResponse("kolektyw2.png", media_type="image/png")

@app.post("/submit")
async def submit_form(title: str = Form(...),prowadzacy: str = Form(...),dropdown_choice: str = Form(...), data: str = Form(...),starting_numerro: str = Form(...),multiline_input: str = Form(...)):
    DBOS.logger.info("--------------------------- called submit")
    file_path = generate_pdf_filename(data, title,dropdown_choice) 
    if dropdown_choice == 'list1':
        DBOS.logger.info("--------------------------- first element from dropwon chosen")
        create_pdf_dorosli(title ,prowadzacy, data, multiline_input, file_path)
    elif dropdown_choice == 'list2':
        DBOS.logger.info("--------------------------- dorosli jednorazowa chosen")
        create_pdf_dorosli_jednorazowa(title ,prowadzacy, data, multiline_input, file_path)
    elif dropdown_choice == 'list3':
        DBOS.logger.info("lista gosci chosen")
        create_pdf_lista_gosci(data, file_path, starting_numerro)
    elif dropdown_choice == 'list4':
        DBOS.logger.info("lista gosci chosen")
        create_pdf_dorosli(title ,prowadzacy, data, multiline_input, file_path)
    else:
        DBOS.logger.info("--------------------------- some another element from dropwon chosen")
        create_pdf_dorosli(title ,prowadzacy, data, multiline_input, file_path)

        
    DBOS.logger.info("-------------------finished submit call")
    return FileResponse(file_path, media_type="application/pdf", filename=file_path)
