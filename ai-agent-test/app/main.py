from fastapi import FastAPI

app = FastAPI(
    title = "AI Agent Test API",
    description = "This is a test API for AI agent.",
    version = "0.162.0",
)

@app.get("/")
async def read_root():
    return {"message": "Welcome to the AI Agent Test API!"}

@app.get("/hellow")
async def health_check():
    return {"status": "ok"}

@app.get("/health")
async def health_check():
    return {"status": "healthy"}