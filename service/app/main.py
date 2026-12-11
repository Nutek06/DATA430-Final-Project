import os
from contextlib import asynccontextmanager

from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

from app.db import create_db_pool
from app.routes import tables, query, spark_jobs, diagnostics


@asynccontextmanager
async def lifespan(app: FastAPI):
    app.state.db_pool = await create_db_pool()
    yield
    await app.state.db_pool.close()


app = FastAPI(
    title="DATA430 Final Project API",
    description="Envoy API Gateway and Sidecar Project",
    version="1.0.0",
    lifespan=lifespan
)


@app.middleware("http")
async def add_backend_instance_header(request: Request, call_next):
    response = await call_next(request)
    response.headers["X-Backend-Instance"] = os.getenv(
        "BACKEND_INSTANCE", "backend-1"
    )
    return response


@app.get("/health")
async def health_check():
    return {
        "status": "healthy",
        "project": "DATA430 Final Project"
    }


app.include_router(tables.router)
app.include_router(query.router)
app.include_router(spark_jobs.router)
app.include_router(diagnostics.router)
