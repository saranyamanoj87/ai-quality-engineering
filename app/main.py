from fastapi import FastAPI

app = FastAPI(
    title="ShopEase AI Shopping Assistant",
    description="AI-powered shopping recommendations",
    version="1.0"
)


@app.get("/")
def home():
    return {
        "message": "ShopEase AI Shopping Assistant is running"
    }