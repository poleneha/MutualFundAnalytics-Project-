import os
import pandas as pd

# Get project root folder
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Read the performance CSV
performance = pd.read_csv(
    os.path.join(BASE_DIR, "data", "raw", "07_scheme_performance.csv")
)

def recommend(risk_level="Medium"):

    if risk_level == "Low":
        result = performance.sort_values(
            by="return_1yr_pct",
            ascending=False
        ).head(5)

    elif risk_level == "High":
        result = performance.sort_values(
            by="return_5yr_pct",
            ascending=False
        ).head(5)

    else:
        result = performance.sort_values(
            by=["return_3yr_pct", "return_5yr_pct"],
            ascending=False
        ).head(5)

    return result


if __name__ == "__main__":
    print(recommend())