from fastapi import APIRouter, HTTPException, Request

router = APIRouter(prefix="/api", tags=["Database"])


@router.get("/tables")
async def list_tables(request: Request):
    pool = request.app.state.db_pool

    async with pool.acquire() as connection:
        rows = await connection.fetch("""
            SELECT table_name
            FROM information_schema.tables
            WHERE table_schema = 'public'
              AND table_type = 'BASE TABLE'
            ORDER BY table_name
        """)

    return {"tables": [row["table_name"] for row in rows]}


@router.get("/tables/{name}/schema")
async def get_table_schema(name: str, request: Request):
    pool = request.app.state.db_pool

    async with pool.acquire() as connection:
        exists = await connection.fetchval("""
            SELECT EXISTS (
                SELECT 1
                FROM information_schema.tables
                WHERE table_schema = 'public'
                  AND table_name = $1
                  AND table_type = 'BASE TABLE'
            )
        """, name)

        if not exists:
            raise HTTPException(status_code=404, detail="Table not found")

        rows = await connection.fetch("""
            SELECT column_name, data_type, is_nullable
            FROM information_schema.columns
            WHERE table_schema = 'public'
              AND table_name = $1
            ORDER BY ordinal_position
        """, name)

    return {
        "table": name,
        "columns": [dict(row) for row in rows]
    }
