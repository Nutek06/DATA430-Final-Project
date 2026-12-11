import os
import threading
import uuid

from fastapi import APIRouter, BackgroundTasks, HTTPException
from pyspark.sql import SparkSession

router = APIRouter(prefix="/api/spark", tags=["Spark Jobs"])

jobs = {}
jobs_lock = threading.Lock()


def run_spark_job(job_id: str):
    with jobs_lock:
        jobs[job_id]["status"] = "running"

    spark = None

    try:
        spark = (
            SparkSession.builder
            .appName(f"DATA430_Final_Project_{job_id}")
            .master(os.getenv("SPARK_MASTER", "spark://spark-master:7077"))
            .getOrCreate()
        )

        result = spark.sparkContext.parallelize([1, 2, 3, 4, 5]).sum()

        with jobs_lock:
            jobs[job_id]["status"] = "completed"
            jobs[job_id]["result"] = {"sum": result}

    except Exception as exc:
        with jobs_lock:
            jobs[job_id]["status"] = "failed"
            jobs[job_id]["error"] = str(exc)

    finally:
        if spark:
            spark.stop()


@router.post("/jobs", status_code=202)
async def submit_spark_job(background_tasks: BackgroundTasks):
    job_id = str(uuid.uuid4())

    with jobs_lock:
        jobs[job_id] = {"status": "queued"}

    background_tasks.add_task(run_spark_job, job_id)

    return {
        "job_id": job_id,
        "status": "queued"
    }


@router.get("/jobs/{job_id}")
async def get_spark_job(job_id: str):
    with jobs_lock:
        job = jobs.get(job_id)

    if job is None:
        raise HTTPException(status_code=404, detail="Job not found")

    return {"job_id": job_id, **job}
