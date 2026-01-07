
from fastapi import FastAPI, Query
from fastapi.middleware.cors import CORSMiddleware
from typing import List
from .services import PubMedService
from .schemas import PublicationDetail

app = FastAPI(title="PubMed API")

app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])
svc = PubMedService()

@app.post("/api/v1/search")
async def search(query: str, page: int = 1, page_size: int = 10):
    return await svc.search(query, page, page_size)

@app.get("/api/v1/details", response_model=List[PublicationDetail])
async def details(ids: List[str] = Query(...)):
    return await svc.details(ids)
