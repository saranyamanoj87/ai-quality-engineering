# ai-quality-engineering
#step1 Build the AI Shopping Assistant API
- FastAPI: Creates our API application.
- app: The application instance.
- @app.get("/"): Defines an API endpoint.
- home(): Returns a JSON response.
uvicorn app.main:app --reload

http://127.0.0.1:8000/docs

#step2 Integerate ollama with FastApi
requests.post()	Sends a request to Ollama
OLLAMA_URL	Ollama's local API endpoint
MODEL	Selects Gemma
prompt	Provides instructions and inventory
response.json()	Extracts the AI-generated response

#step 3 Expose the AI functionality through FastAPI

POST /shopping-recommendations
Gemma should generate the recommendations, and FastAPI should return them.