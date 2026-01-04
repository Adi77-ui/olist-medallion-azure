# =========================================================
# Bronze → Silver Transformation
# Dataset: Olist Orders
# =========================================================

from pyspark.sql.functions import (
    col,
    to_timestamp,
    current_timestamp
)

# -----------------------------
# Paths (kept explicit on purpose)
# -----------------------------
BRONZE_PATH = "abfss://bronze@stmedalliondlake.dfs.core.windows.net/olist/orders/2026/01/04/"
SILVER_PATH = "abfss://silver@stmedalliondlake.dfs.core.windows.net/olist/orders/"

# -----------------------------
# Read Bronze (raw CSV)
# -----------------------------
bronze_df = (
    spark.read
    .option("header", "true")
    .option("inferSchema", "true")
    .csv(BRONZE_PATH)
)

# -----------------------------
# Basic data cleansing
# (NO business logic yet)
# -----------------------------
silver_df = (
    bronze_df
    .dropDuplicates(["order_id"])  # idempotency
    .withColumn(
        "order_purchase_timestamp",
        to_timestamp(col("order_purchase_timestamp"))
    )
    .withColumn(
        "order_approved_at",
        to_timestamp(col("order_approved_at"))
    )
    .withColumn(
        "order_delivered_carrier_date",
        to_timestamp(col("order_delivered_carrier_date"))
    )
    .withColumn(
        "order_delivered_customer_date",
        to_timestamp(col("order_delivered_customer_date"))
    )
    .withColumn(
        "order_estimated_delivery_date",
        to_timestamp(col("order_estimated_delivery_date"))
    )
    .withColumn(
        "silver_ingestion_ts",
        current_timestamp()
    )
)

# -----------------------------
# Write Silver (Delta Lake)
# -----------------------------
(
    silver_df
    .write
    .format("delta")
    .mode("overwrite")              # safe for first load
    .option("overwriteSchema", "true")
    .save(SILVER_PATH)
)

# -----------------------------
# End of Silver pipeline
# -----------------------------
