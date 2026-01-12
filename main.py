from fastapi import FastAPI
from enum import Enum

app = FastAPI()

@app.get('/test')
async def test():
    return "**WELCOME TO FASTAPI APPLICATION**"

class AvailableCuisines(str, Enum):
    indian = "Indian"
    chinese = "Chinese"
    italian = "Italian"
    mexican = "Mexican"
    thai = "Thai"


@app.get('/get_fooditems/{cusine}')
async def get_fooditems(cusine: AvailableCuisines):
    return {"cusine": cusine, "message": f"You have selected {cusine} cuisine."}