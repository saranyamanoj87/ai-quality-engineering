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

### Evaluation Metrics

| Metric | Purpose |
|---|---|
| Answer Relevancy | Validates whether the recommendation is relevant to the user's question. |
| G-Eval | Evaluates recommendations against custom business requirements. 

### Evaluator Validation

Before relying on the evaluator to assess application quality,
controlled responses are used to validate its judgments
independently of the application.

### Key Learnings

- A relevant AI response is not necessarily functionally correct.
- Custom evaluation criteria help assess business-specific quality.
- Evaluator reliability should be assessed before relying on
  evaluation results.
