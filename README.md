# ai-quality-engineering
- FastAPI: Creates our API application.
- app: The application instance.
- @app.get("/"): Defines an API endpoint.
- home(): Returns a JSON response.
uvicorn app.main:app --reload
http://127.0.0.1:8000/docs