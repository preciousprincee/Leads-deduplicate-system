import pandas as pd


# =========================
# MATCH AGAINST EXISTING DB
# =========================

def match_existing_leads(
    new_df: pd.DataFrame,
    existing_df: pd.DataFrame
) -> pd.DataFrame:
    """
    Match new records against existing database
    using:
    1. email_key
    2. phone_key
    """

    # =========================
    # BUILD LOOKUPS
    # =========================

    email_lookup = dict(
        zip(
            existing_df["email_key"],
            existing_df["lead_id"]
        )
    )

    phone_lookup = dict(
        zip(
            existing_df["phone_key"],
            existing_df["lead_id"]
        )
    )

    matched_ids = []
    match_sources = []

    # =========================
    # MATCHING LOOP
    # =========================

    for _, row in new_df.iterrows():

        email = row["email_key"]
        phone = row["phone_key"]

        # -------------------------
        # EMAIL MATCH
        # -------------------------

        if pd.notnull(email) and email in email_lookup:

            matched_ids.append(
                email_lookup[email]
            )

            match_sources.append("email")

        # -------------------------
        # PHONE MATCH
        # -------------------------

        elif pd.notnull(phone) and phone in phone_lookup:

            matched_ids.append(
                phone_lookup[phone]
            )

            match_sources.append("phone")

        # -------------------------
        # NEW RECORD
        # -------------------------

        else:

            matched_ids.append(None)

            match_sources.append(None)

    # =========================
    # STORE RESULTS
    # =========================

    new_df["existing_lead_id"] = matched_ids

    new_df["match_source"] = match_sources

    return new_df


# =========================
# SPLIT NEW VS EXISTING
# =========================

def split_new_and_existing(df: pd.DataFrame):

    existing_records = df[
        df["existing_lead_id"].notnull()
    ]

    new_records = df[
        df["existing_lead_id"].isnull()
    ]

    return existing_records, new_records    