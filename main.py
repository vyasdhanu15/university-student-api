
from fastapi import FastAPI
from route.studentroute import router

app = FastAPI(
    title="University Student CRUD API",
    description="FastAPI application for managing university students",
    version="1.0.0"
)

app.include_router(router)


@app.get("/")
def home():
    return {
        "message": "University Student CRUD API is running"
    }
