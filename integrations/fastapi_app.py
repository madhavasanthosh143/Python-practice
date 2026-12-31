"""Small typed FastAPI service.

Run: python -m uvicorn integrations.fastapi_app:app --reload
Expected GET /health output: {"status": "ok"}
Expected GET /greet/Xenovex output: {"message": "Hello, Xenovex!"}
"""

from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="Xenovex Interview Prep API", version="1.0.0")


class HealthResponse(BaseModel):
    status: str


class GreetingResponse(BaseModel):
    message: str


@app.get("/health", response_model=HealthResponse)
def health_check() -> HealthResponse:
    return HealthResponse(status="ok")


@app.get("/greet/{name}", response_model=GreetingResponse)
def greet(name: str) -> GreetingResponse:
    return GreetingResponse(message=f"Hello, {name}!")
