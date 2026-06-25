from fastapi import FastAPI

app=FastAPI(
    title="MetricsTrail API",
    version="0.1.0",
)
@app.get("/")
async def root():
    return {"message": "Welcome to MetricsTrail"}

@app.get("/health")
async def health():
    return {"Status": "healthy "}

