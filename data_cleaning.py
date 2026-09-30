import os
import pandas as pd

RAW_PATH = "data/raw"
PROCESSED_PATH = "data/processed"

# Create processed folder if not exists
os.makedirs(PROCESSED_PATH, exist_ok=True)

for file in os.listdir(RAW_PATH):
    if file.endswith(".csv"):
        print("Processing:", file)

        file_path = os.path.join(RAW_PATH, file)
        df = pd.read_csv(file_path)

        # Basic cleaning
        df.drop_duplicates(inplace=True)
        df.dropna(how='all', inplace=True)

        # Save cleaned file
        output_path = os.path.join(PROCESSED_PATH, file)
        df.to_csv(output_path, index=False)

        print("Saved:", output_path)