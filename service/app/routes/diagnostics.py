import asyncio

from fastapi import APIRouter, HTTPException, Query, Request

router = APIRouter(prefix="/api", tags=["Observability"])


@router.get("/slow")
async def slow_endpoint(
    seconds: float = Query(default=2, ge=0, le=60)
):
    await asyncio.sleep(seconds)

    return {
        "status": "completed",
        "delay_seconds": seconds
    }


@router.get("/fail")
async def fail_endpoint(
    request: Request,
    code: int = Query(default=500, ge=400, le=599)
):
    raise HTTPException(
        status_code=code,
        detail="Intentional failure for Envoy testing"
    )
