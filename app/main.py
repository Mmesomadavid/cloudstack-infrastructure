from fastapi import FastAPI

app = FastAPI(
    title="CloudStack API",
    description="Production-style cloud infrastructure demonstration API",
    version="0.1.0",
)


@app.get("/")
def root():
    return {
        "message": "CloudStack API is running"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "service": "cloudstack-api",
        "version": "0.1.0",
    }