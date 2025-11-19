from fastapi import FastAPI
from pydantic import BaseModel
from typing import List

class Position(BaseModel):
    symbol: str
    quantity: float
    price: float

class EvaluateRequest(BaseModel):
    positions: List[Position]

class EvaluateResponse(BaseModel):
    evaluation: str

app = FastAPI()

@app.post("/evaluate_positions", response_model=EvaluateResponse)
async def evaluate_positions(request: EvaluateRequest):
    net_positions = sum(pos.quantity for pos in request.positions)
    evaluation = f"You have a net quantity of {net_positions} across {len(request.positions)} positions."
    return {"evaluation": evaluation}
