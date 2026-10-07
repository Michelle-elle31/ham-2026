from fastapi import FastAPI

from db import get_stations

app = FastAPI()


@app.get("/")
def home():
    return {
        "message": "Contest Hunter OK"
    }


@app.get("/api/stations")
def stations():

    return get_stations()
