from fastapi import FastAPI, Body
from typing import Any

app = FastAPI()


@app.get("/hello")
def hello(name: str = "World"):
    return {"message": f"Hello, {name}!"}


@app.post("/echo")
def echo(body: Any = Body(...)):
    return body


@app.get("/add")
def add(a: float, b: float):
    return {"result": a + b}


@app.get("/multiply")
def multiply(a: float, b: float):
    return {"result": a * b}
