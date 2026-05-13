# pipeline/clean.py

import pandas as pd


# ==================================================
# STANDARDIZE COLUMN NAMES
# ==================================================

def standardize_columns(df: pd.DataFrame) -> pd.DataFrame:
    """
    Standardize column names:
    - lowercase
    - remove spaces
    - replace spaces with underscores
    """

    df.columns = (
        df.columns
        .str.strip()
        .str.lower()
        .str.replace(" ", "_")
    )

    return df


# ==================================================
# CLEAN NAME FIELDS
# ==================================================

def clean_names(df: pd.DataFrame) -> pd.DataFrame:
    """
    Clean first_name and last_name columns.
    """

    if "first_name" in df.columns:

        df["first_name"] = (
            df["first_name"]
            .astype(str)
            .str.strip()
            .str.lower()
        )

    if "last_name" in df.columns:

        df["last_name"] = (
            df["last_name"]
            .astype(str)
            .str.strip()
            .str.lower()
        )

    return df


# ==================================================
# CLEAN EMAILS
# ==================================================

def clean_emails(df: pd.DataFrame) -> pd.DataFrame:
    """
    Standardize email formatting.
    """

    if "email" in df.columns:

        df["email"] = (
            df["email"]
            .astype(str)
            .str.strip()
            .str.lower()
        )

    return df


# ==================================================
# NORMALIZE PHONE NUMBERS
# ==================================================

# def normalize_phones(df: pd.DataFrame) -> pd.DataFrame:
#     """
#     Remove non-numeric characters from phone numbers.
#     """

#     if "phone" in df.columns:

#         df["phone"] = (
#             df["phone"]
#             .astype(str)
#             .str.replace(r"\D", "", regex=True)
#         )

#     return df
def normalize_phone(df):

    if "phone" not in df.columns:

        if "phone_number" in df.columns:
            df["phone"] = df["phone_number"]

        elif "mobile" in df.columns:
            df["phone"] = df["mobile"]

        else:
            df["phone"] = None

    df["phone"] = (
        df["phone"]
        .astype(str)
        .str.replace(r"\D", "", regex=True)
        .replace("nan", None)
    )

    return df

def normalize_linkedin(df):

    if "linkedin" not in df.columns:

        if "linkedin_url" in df.columns:
            df["linkedin"] = df["linkedin_url"]

        elif "profile" in df.columns:
            df["linkedin"] = df["profile"]

        else:
            df["linkedin"] = None

    df["linkedin"] = (
        df["linkedin"]
        .astype(str)
        .str.lower()
        .str.strip()
        .replace("nan", None)
    )

    return df

# ==================================================
# CLEAN COMPANY NAMES
# ==================================================

def clean_company(df: pd.DataFrame) -> pd.DataFrame:
    """
    Standardize company names.
    """

    if "company" in df.columns:

        df["company"] = (
            df["company"]
            .astype(str)
            .str.strip()
            .str.lower()
        )

    return df


# ==================================================
# CLEAN LINKEDIN URLS
# ==================================================

def clean_linkedin(df: pd.DataFrame) -> pd.DataFrame:
    """
    Standardize LinkedIn URLs.
    """

    if "linkedin_url" in df.columns:

        df["linkedin_url"] = (
            df["linkedin_url"]
            .astype(str)
            .str.strip()
            .str.lower()
        )

    return df


# ==================================================
# REMOVE DUPLICATE ROWS
# ==================================================

def remove_exact_duplicates(df: pd.DataFrame) -> pd.DataFrame:
    """
    Remove exact duplicate rows.
    """

    df = df.drop_duplicates()

    return df


# ==================================================
# HANDLE MISSING VALUES
# ==================================================

def handle_missing_values(df: pd.DataFrame) -> pd.DataFrame:
    """
    Replace common null-like values.
    """

    df = df.replace(
        ["", "nan", "None", "null"],
        pd.NA
    )

    return df


# ==================================================
# MASTER CLEANING PIPELINE
# ==================================================

def clean_data(df: pd.DataFrame) -> pd.DataFrame:
    """
    Run complete cleaning pipeline.
    """

    # Standardize schema
    df = standardize_columns(df)

    # Clean fields
    df = clean_names(df)

    df = clean_emails(df)

    df = normalize_phone(df)

    df = clean_company(df)

    df = clean_linkedin(df)

    # Handle missing values
    df = handle_missing_values(df)

    # Remove exact duplicates
    df = remove_exact_duplicates(df)

    return df