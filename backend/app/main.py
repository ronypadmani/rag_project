from fastapi import FastAPI

app = FastAPI(
    title="RAG Application API",
    description="Backend API for the RAG application",
    version="1.0.0"
)


@app.get("/")
def root():
    return {
        "message": "RAG Application API is running"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }