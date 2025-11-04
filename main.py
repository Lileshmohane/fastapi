from fastapi import FastAPI
from pydantic import BaseModel
import json
app = FastAPI()

def load_data():
    with open("data.json", "r") as f:
       data = json.load(f)
    return data
def hello():
    return {"Hello": "World"}

@app.get("/items/{item_id}")
def read_item(item_id: int, q: str = None):
    return {"item_id": item_id, "q": q}

@app.get("/detail")
def read_detail():
    data =load_data()
    return data