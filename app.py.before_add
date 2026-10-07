from fastapi import FastAPI, Request
from fastapi.templating import Jinja2Templates

from db import get_stations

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
