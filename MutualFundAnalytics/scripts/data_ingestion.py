import pandas as pd
import os

folder = "data/raw"

for file in os.listdir(folder):
    if file.endswith(".csv"):
        path = os.path.join(folder, file)

        df = pd.read_csv(path)

        print("\nFile:", file)
        print("Shape:", df.shape)
        print("\nColumns:")
        print(df.columns)
        print("\nFirst 5 Rows:")
        print(df.head())