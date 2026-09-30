import pandas as pd

# Load cleaned data
df = pd.read_csv("data/processed/07_scheme_performance.csv")

# Show data
print(df.head())

# Summary
print(df.describe())