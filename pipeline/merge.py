import pandas as pd


def merge_duplicate_group(group: pd.DataFrame) -> dict:
    """
    Merge a group of duplicate rows into one master record.
    Keeps the first non-null value for each column.
    """

    merged_record = {}

    for column in group.columns:
        values = group[column].dropna()

        if not values.empty:
            merged_record[column] = values.iloc[0]
        else:
            merged_record[column] = None

    return merged_record
def merge_email_duplicates(df: pd.DataFrame) -> pd.DataFrame:
    """
    Merge duplicate records grouped by email.
    """

    merged_records = []

    grouped = df.groupby("email_key")

    for _, group in grouped:

        # If only one record exists, keep it
        if len(group) == 1:
            merged_records.append(group.iloc[0].to_dict())

        # If duplicates exist, merge them
        else:
            merged = merge_duplicate_group(group)
            merged_records.append(merged)

    return pd.DataFrame(merged_records)