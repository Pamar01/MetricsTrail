from fastapi import FastAPI

from app.api.v1.auth import router as auth_router

app.include_router(user_router)

app = FastAPI(
    title="MetricsTrail",
)

app.include_router(auth_router)


@app.get("/")
def root():
    return {"message": "MetricsTrail API"}