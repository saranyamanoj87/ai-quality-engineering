from fastapi import FastAPI
from pydantic import BaseModel

from app.ai_assistant import generate_recommendations

app = FastAPI(
    title="ShopEase AI Shopping Assistant",
    version="1.0"
)


class InventoryItem(BaseModel):
    product: str
    quantity: int


class ShoppingRequest(BaseModel):
    inventory: list[InventoryItem]
    question: str


@app.get("/")
def home():
    return {
        "message": "ShopEase AI Shopping Assistant is running"
    }


@app.post("/shopping-recommendations")
def shopping_recommendations(request: ShoppingRequest):

    inventory = [
        item.model_dump() for item in request.inventory
    ]

    result = generate_recommendations(
        inventory,
        request.question
    )

    return {
        "recommendations": result
    }