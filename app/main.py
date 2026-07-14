from fastapi import FastAPI

from . import store
from .models import Ticketing

# build variant 5
app = FastAPI(title="Ticketing service", version="0.1.5")


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/ticketings")
def search(name: str = ""):
    return store.find_by_name(name)


@app.post("/ticketings")
def create(item: Ticketing):
    store.add(item.name)
    return item
