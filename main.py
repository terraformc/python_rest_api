from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class Numbers(BaseModel):
    a: float
    b: float

@app.post("/add")
def add(numbers: Numbers):
    result = numbers.a + numbers.b
    return {"operation": "addition", "result": result}

@app.post("/subtract")
def subtract(numbers: Numbers):
    result = numbers.a - numbers.b
    return {"operation": "subtraction", "result": result}
