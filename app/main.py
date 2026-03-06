from fastapi import FastAPI
from app.routes import router

app = FastAPI(
    title="Passos Mágicos - Risk API",
    version="1.0"
)

app.include_router(router)