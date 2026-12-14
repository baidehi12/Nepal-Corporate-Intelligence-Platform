from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from api.services.db import query
from api.routes.ranking import router as ranking_router
from api.routes.companies import router as companies_router

app = FastAPI(title="Nepal Corporate Intelligence API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["GET"],
    allow_headers=["*"],
)

app.include_router(ranking_router)
app.include_router(companies_router)


@app.get("/health")
def health():
    query("SELECT 1")
    return {"status": "ok"}