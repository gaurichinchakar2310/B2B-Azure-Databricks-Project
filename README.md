# B2B Data Pipeline

## Approach

We implemented a multi-layer architecture:
- Bronze: Raw ingestion
- Silver: Cleaned & standardized data
- Gold: Aggregated daily sales

## Key Features
- Handles multiple schemas
- Vendor-specific transformations
- Scalable with PySpark

## Assumptions
- Each dataset contains date, SKU, units, and revenue in some form
- Missing values are dropped or treated as 0

## Challenges
- Schema inconsistency
- Column naming differences
- Data type mismatches

## How to Run
1. Upload data to ADLS
2. Run notebooks in order:
   - 01_ingestion
   - 02_processing
   - 03_aggregation

## Output Schema
- date
- sku
- total_units
- total_revenue
- data_source