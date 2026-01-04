# =========================================================
# Silver → Gold Transformation
# Dataset: Olist Orders
# Purpose: Business-level aggregations
# =========================================================

from pyspark.sql.functions import (
    col,
    count,
    to_date
)

# -----------------------------
# Paths
# -----------------------------
SILVER_PATH = "abfss://silver@stmedalliondlake.dfs.core.windows.net/olist/orders/"
GOLD_PATH = "abfss://gold@stmedalliondlake.dfs.core.windows.net/reporting/fact_orders/"

# -----------------------------
# Read Silver (Delta)
# -----------------------------
silver_df = spark.read.format("delta").load(SILVER_PATH)

# -----------------------------
# Business logic
# -----------------------------

# Orders per day
orders_per_day = (
    silver_df
    .withColumn("order_date", to_date(col("order_purchase_timestamp")))
    .groupBy("order_date")
    .agg(
        count("*").alias("total_orders")
    )
)

# -----------------------------
# Write Gold (Delta)
# -----------------------------
(
    orders_per_day
    .write
    .format("delta")
    .mode("overwrite")   # acceptable for initial Gold build
    .save(GOLD_PATH)
)

# -----------------------------
# End of Gold pipeline
# -----------------------------
