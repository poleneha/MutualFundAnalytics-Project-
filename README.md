Mutual Fund Analytics

Project Overview

This project fetches mutual fund Net Asset Value (NAV) data from the MFAPI and performs basic data ingestion and data quality checks. It demonstrates an automated data collection workflow using Python.


## Folder Structure

```text
MutualFundAnalytics/
├── data/
│   ├── raw/
│   └── processed/
├── scripts/
│   ├── live_nav_fetch.py
│   └── data_ingestion.py
├── reports/
│   └── data_quality_summary.txt
└── README.md


Technologies Used

- Python
- Pandas
- Requests
- MFAPI

Project Workflow

1. Fetch mutual fund NAV data from MFAPI.
2. Save the retrieved data in CSV format.
3. Perform data ingestion using Python.
4. Generate a data quality summary report.

Project Output

- Raw NAV Data: "data/raw/hdfc_top100_nav.csv"
- Data Quality Report: "reports/data_quality_summary.txt"

Key Features

- Live NAV data fetching through MFAPI.
- Automated CSV data storage.
- Data ingestion using Python and Pandas.
- Basic data quality checks.
- Generation of a data quality report.


How to Run

1. Install dependencies

pip install pandas requests

2. Run the NAV fetching script

python scripts/live_nav_fetch.py

3. Run the data ingestion script

python scripts/data_ingestion.py

Author

Neha Pole

- GitHub: "poleneha" (https://github.com/poleneha)
- LinkedIn: "Neha Pole" (https://www.linkedin.com/in/neha-pole-586a4335b/)