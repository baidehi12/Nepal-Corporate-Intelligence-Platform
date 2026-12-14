from fastapi import APIRouter
from api.services.db import query

router = APIRouter()


@router.get("/ranking")
def ranking():
    return query("SELECT * FROM v_company_ranking ORDER BY pe_valid NULLS LAST")