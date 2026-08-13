from pyspark.sql.functions import col


def standardize_columns(df, vendor):
    if vendor == "blinkit":
        return df.select(
            col("date"),
            col("sku"),
            col("units_sold").alias("units"),
            col("revenue")
        )

    elif vendor == "zepto":
        return df.select(
            col("order_date").alias("date"),
            col("product_id").alias("sku"),
            col("qty").alias("units"),
            col("amount").alias("revenue")
        )

    elif vendor == "nykaa":
        return df.select(
            col("dt").alias("date"),
            col("item_code").alias("sku"),
            col("quantity").alias("units"),
            col("total_price").alias("revenue")
        )

    elif vendor == "myntra":
        return df.select(
            col("date"),
            col("sku_id").alias("sku"),
            col("units"),
            col("sales_value").alias("revenue")
        )

    else:
        raise ValueError("Unknown vendor")