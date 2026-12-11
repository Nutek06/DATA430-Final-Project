import re
from fastapi import APIRouter, HTTPException, Request
from pydantic import BaseModel

router = APIRouter(prefix="/api", tags=["SQL Query"])


class QueryRequest(BaseModel):
    sql: str


@router.post("/query")
async def execute_query(payload: QueryRequest, request: Request):
    sql = payload.sql.strip()

    # Allow only a single SELECT statement.
    if not re.match(r"^SELECT\b", sql, re.IGNORECASE):
        raise HTTPException(
            status_code=400,
            detail="Only SELECT queries are allowed"
        )

    cleaned_sql = sql.rstrip().rstrip(";")

    if ";" in cleaned_sql:
        raise HTTPException(
            status_code=400,
            detail="Only one SQL statement is allowed"
        )

    pool = request.app.state.db_pool

    try:
        async with pool.acquire() as connection:
            async with connection.transaction(readonly=True):
                rows = await connection.fetch(cleaned_sql)

        return {
            "row_count": len(rows),
            "results": [dict(row) for row in rows]
        }

    except HTTPException:
        raise
    except Exception as exc:
        raise HTTPException(
            status_code=400,
            detail=f"Query failed: {str(exc)}"
        )
