import pandas as pd


def get_next_id_number(existing_df):

    if existing_df.empty:
        return 100000000

    ids = (
        existing_df["lead_id"]
        .dropna()
        .astype(str)
        .str.replace("DB", "")
        .astype(int)
    )

    return ids.max() + 1


def generate_lead_ids(
    df: pd.DataFrame,
    existing_df: pd.DataFrame = pd.DataFrame()
):

    start_number = get_next_id_number(existing_df)

    df = df.copy()

    df["lead_id"] = [
        f"DB{start_number + i}"
        for i in range(len(df))
    ]

    return df