from fastapi import FastAPI

from .routes import router

app = FastAPI(
    title="Cost Efficient RAG API",
    version="1.0.0",
)

app.include_router(router)


@app.get("/health")
def health():

    return {
        "status": "healthy"
    }