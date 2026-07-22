from fastapi import FastAPI

app = FastAPI(
    title="NAVORA API",
    description="Africa's Intelligent Mobility & Logistics Platform",
    version="0.1.0",
)


@app.get("/")
async def root():
    return {
        "message": "Welcome to NAVORA 🚀",
        "status": "running",
        "version": "0.1.0",
    }


@app.get("/health")
async def health():
    return {
        "status": "healthy"
    }