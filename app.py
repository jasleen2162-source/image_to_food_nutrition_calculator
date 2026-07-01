from fastapi import FastAPI

from api.routes import router

app = FastAPI(
    title="Food Vision RAG"
)

app.include_router(router)