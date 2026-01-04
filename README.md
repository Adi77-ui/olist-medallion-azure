\# Azure Medallion Architecture – Olist E-Commerce Data


\## Overview

This project implements an end-to-end \*\*Azure Data Engineering pipeline\*\* using the

\*\*Medallion Architecture (Bronze → Silver → Gold)\*\* on Azure.



The goal is to demonstrate \*\*production-style data ingestion, storage design,

and transformation patterns\*\* using Azure-native services.



---



\## Architecture

\*\*Bronze Layer\*\*

\- Raw CSV ingestion using \*\*Azure Data Factory\*\*

\- Data stored in \*\*ADLS Gen2\*\*

\- Date-partitioned folders (`yyyy/mm/dd`)

\- Append-style raw data (no transformations)



\*\*Silver Layer\*\*

\- Data processed using \*\*Azure Databricks (Apache Spark)\*\*

\- Written in \*\*Delta Lake format\*\*

\- Schema enforcement and timestamp normalization

\- Designed for downstream analytics and incremental processing



\*\*Gold Layer\*\*

\- Business-level aggregations (fact tables)

\- Optimized for reporting and BI use cases

\- Implemented using Delta Lake (planned)



---



\## Tech Stack

\- Azure Data Factory (ADF)

\- Azure Data Lake Storage Gen2 (ADLS)

\- Azure Databricks

\- Apache Spark (PySpark)

\- Delta Lake

\- Azure Managed Identity (RBAC)



---



\## Pipeline Flow

1\. Source CSV ingested via Azure Data Factory Copy Activity

2\. Data landed in \*\*Bronze\*\* layer (`bronze/olist/orders/yyyy/mm/dd/orders.csv`)

3\. Databricks reads Bronze data and prepares \*\*Silver Delta tables\*\*

4\. Gold layer aggregates derived from Silver (planned)



---



\## Repository Structure

olist-medallion-azure/

│

├── adf/

│   ├── pipelines/

│   │   └── pl\_bronze\_olist\_orders.json

│   └── datasets/

│       ├── ds\_bronze\_olist\_orders.json

│       └── ds\_silver\_olist\_orders.json

│

├── databricks/

│   ├── bronze\_to\_silver\_olist\_orders.py

│   ├── silver\_to\_gold\_orders.py

│

├── config/

│   └── paths.json

│

├── screenshots/

│   ├── adf\_success.png

│   └── bronze\_orders\_csv.png

│

└── README.md





---



\## Current Status

Bronze ingestion executed and validated  
ADF pipeline tested successfully  
Bronze data verified in ADLS  
Silver transformation logic written (pending execution)  
Gold aggregation logic prepared  

### Azure Data Factory – Bronze Ingestion Success

![ADF Pipeline Success](screenshots/adf_pipeline_success.png)

### Bronze Layer – Data Landed in ADLS Gen2

![Bronze Orders CSV](screenshots/bronze_orders_csv.png)

---



\## Key Design Decisions

\- Managed Identity used instead of storage account keys

\- Date-partitioned Bronze layer for incremental ingestion

\- Delta Lake used only in Silver and Gold layers

\- One file per ingestion run to ensure idempotency

\- Separation of ingestion (ADF) and transformation (Databricks)



---



\## Future Enhancements

\- Incremental MERGE logic using Delta Lake

\- Data quality checks before Silver writes

\- Gold-level fact and dimension modeling

\- CI/CD using Azure DevOps or GitHub Actions



---



\## Notes

This project focuses on \*\*engineering correctness and design decisions\*\*

rather than UI-driven analytics. It is intended as a

\*\*resume-grade Azure Data Engineering portfolio project\*\*.



