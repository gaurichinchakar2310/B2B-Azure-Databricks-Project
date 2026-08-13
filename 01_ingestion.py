from pyspark.sql import SparkSession
from src.config import RAW_PATH

spark = SparkSession.builder.getOrCreate()

vendors = {
    "blinkit": "/mnt/data/01-31-jan-2026-Blinkit-Sales.csv",
    "zepto": "/mnt/data/01-31-jan-2026-Zepto.csv",
    "nykaa": "/mnt/data/1-31-Jan-Naykaa-online.csv",
    "myntra": "/mnt/data/myntra-jan26.csv"
}

for vendor, path in vendors.items():
    df = spark.read.option("header", True).csv(path)
    df.write.mode("overwrite").parquet(f"{RAW_PATH}/{vendor}")