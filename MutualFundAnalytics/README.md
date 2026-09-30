# Mutual Fund Analytics

## Project Overview
This project fetches mutual fund NAV data from MFAPI and performs basic data ingestion and quality checks.

## Folder Structure

data/raw - Raw CSV files
data/processed - Processed data

scripts/
- live_nav_fetch.py
- data_ingestion.py

reports/
- data_quality_summary.txt

## Technologies Used

- Python
- Pandas
- Requests

## Workflow

1. Fetch NAV data from MFAPI
2. Save data as CSV
3. Perform data ingestion
4. Generate data quality report

## Output

Generated file:
data/raw/hdfc_top100_nav.csv

Report:
reports/data_quality_summary.txt