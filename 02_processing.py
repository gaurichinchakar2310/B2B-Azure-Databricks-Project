from pyspark.sql.functions import col, sum as _sum
from src.config import RAW_PATH, PROCESSED_PATH
from src.transformations import standardize_columns

vendors = ["blinkit", "zepto", "nykaa", "myntra"]

final_df = None

for vendor in vendors:
    df = spark.read.parquet(f"{RAW_PATH}/{vendor}")
    df = standardize_columns(df, vendor)
    df = df.withColumn("data_source", col("source"))

    if final_df is None:
        final_df = df
    else:
        final_df = final_df.unionByName(df)

final_df.write.mode("overwrite").parquet(PROCESSED_PATH)