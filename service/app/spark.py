import os
from pyspark.sql import SparkSession


def get_spark():
    spark_master = os.getenv(
        "SPARK_MASTER",
        "spark://spark-master:7077"
    )

    return (
        SparkSession.builder
        .appName("DATA430_Final_Project")
        .master(spark_master)
        .getOrCreate()
    )
