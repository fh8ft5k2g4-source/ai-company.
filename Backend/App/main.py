from fastapi import FastAPI

app = FastAPI(
    title="Our AI Engine",
    description="The central engine of our AI assistant",
    version="0.1.0"
)


@app.get("/")
def home():
    return {
        "company": "AI Company",
        "engine": "Our AI Engine",
        "version": "0.1.0",
        "status": "operational"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }
