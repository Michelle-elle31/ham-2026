from fastapi import FastAPI, Request, Form
from fastapi.responses import RedirectResponse
from fastapi.templating import Jinja2Templates

from db import get_stations, add_station

app = FastAPI()

templates = Jinja2Templates(directory="templates")


@app.get("/")
def home(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={}
    )


@app.get("/api/stations")
def stations():
    return get_stations()

@app.get("/add")
def add_page(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="add.html",
        context={}
    )


@app.post("/add")
def add_station_post(
    callsign: str = Form(...),
    message: str = Form(...)
):
    add_station(
        callsign,
        message
    )

    return RedirectResponse(
        url="/",
        status_code=303
    )
