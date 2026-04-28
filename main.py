from fastapi import FastAPI
from datetime import datetime

app = FastAPI()


@app.get("/")
def root():
    return {"message": "Hello from Python Backend!", "version": "1.0.0"}


@app.get("/health")
def health():
    return {"status": "ok", "timestamp": datetime.utcnow().isoformat()}


@app.get("/info")
def info():
    return {
        "app": "python-backend",
        "version": "1.0.0",
        "author": "Shohabbos",
        "stack": ["FastAPI", "Docker", "Kubernetes"]
    }
