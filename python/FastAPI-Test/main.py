from typing import Annotated

from fastapi import FastAPI, HTTPException, Query
from pydantic import BaseModel, Field

app = FastAPI()

class Item(BaseModel):
    name : str
    description : str 
    price : float
    tax : float

@app.get("/items")
async def read_items():
    return ({
        "message" : "Items are empty"
    })

@app.post("/items")
async def create_items(item:Item):
    return item