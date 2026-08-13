from pyspark.sql.functions import sum as _sum
from src.config import PROCESSED_PATH, OUTPUT_PATH


 df = spark.read.parquet(PROCESSED_PATH)

final = df.groupBy("date", "sku", "data_source") \
    .agg(
        _sum("units").alias("total_units"),
        _sum("revenue").alias("total_revenue")
    )

final.write.mode("overwrite").csv(OUTPUT_PATH, header=True)