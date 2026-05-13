import pandas as pd
import os

def load_and_merge_leads(folder_path: str):
    files = [f for f in os.listdir(folder_path) if f.endswith(".csv")]
    
    dataframes = []

    for file in files:
        path = os.path.join(folder_path, file)
        df = pd.read_csv(path)

        # Track origin (critical for debugging + audit trail)
        df["source_file"] = file

        dataframes.append(df)

    combined_df = pd.concat(dataframes, ignore_index=True)

    return combined_df