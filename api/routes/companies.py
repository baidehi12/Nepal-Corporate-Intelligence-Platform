from fastapi import APIRouter, HTTPException
from api.services.db import query

router = APIRouter()


@router.get("/companies")
def companies():
    return query(
        "SELECT symbol, company_name, sector FROM v_company_ranking ORDER BY symbol"
    )


@router.get("/companies/{symbol}")
def company(symbol: str):
    rows = query(
        "SELECT * FROM company_snapshot WHERE symbol = %s "
        "ORDER BY scraped_date DESC LIMIT 1",
        (symbol.upper(),),
    )
    if not rows:
        raise HTTPException(status_code=404, detail="Company not found")
    return rows[0]


@router.get("/sectors")
def sectors():
    return query(
        """
        SELECT sector,
               count(*) AS companies,
               round(avg(pe_valid)::numeric, 2) AS avg_pe,
               round(avg(pbv)::numeric, 2) AS avg_pbv
        FROM v_company_ranking
        GROUP BY sector
        ORDER BY sector
        """
    )