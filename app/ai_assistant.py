import requests

OLLAMA_URL = "http://localhost:11434/api/generate"

MODEL = "gemma4:e2b"


def generate_recommendations(inventory, question):

    prompt = f"""
    You are the ShopEase AI Shopping Assistant.

    Your responsibility is to recommend shopping products
    based on the user's existing inventory.

    Inventory:
    {inventory}

    User question:
    {question}

    Rules:
    1. Recommend products with zero quantity.
    2. Do not recommend products already available.
    3. Do not invent inventory information.
    4. Keep recommendations concise.

    Provide shopping recommendations.
    """

    response = requests.post(
        OLLAMA_URL,
        json={
            "model": MODEL,
            "prompt": prompt,
            "stream": False
        },
        timeout=120
    )

    response.raise_for_status()

    return response.json()["response"]