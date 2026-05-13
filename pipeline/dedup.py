import pandas as pd

# =========================
# NAME NORMALIZATION
# =========================

def create_full_name(df: pd.DataFrame) -> pd.DataFrame:

    if "full_name" in df.columns:
        df["full_name"] = (
            df["full_name"]
            .fillna("")
            .astype(str)
            .str.strip()
            .str.lower()
        )

    elif "first_name" in df.columns and "last_name" in df.columns:
        df["full_name"] = (
            df["first_name"].fillna("").astype(str) + " " +
            df["last_name"].fillna("").astype(str)
        ).str.strip().str.lower()

    elif "name" in df.columns:
        df["full_name"] = (
            df["name"]
            .fillna("")
            .astype(str)
            .str.strip()
            .str.lower()
        )

    else:
        df["full_name"] = ""

    return df


# =========================
# DEDUP KEY CREATION (SAFE)
# =========================

def prepare_dedup(df: pd.DataFrame) -> pd.DataFrame:

    # Ensure full_name exists
    df = create_full_name(df)

    # -------------------------
    # EMAIL KEY
    # -------------------------
    if "email" in df.columns:
        df["email_key"] = (
            df["email"]
            .fillna("")
            .astype(str)
            .str.lower()
            .str.strip()
        )
    else:
        df["email_key"] = ""

    # -------------------------
    # PHONE KEY
    # -------------------------
    if "phone" in df.columns:
        df["phone_key"] = (
            df["phone"]
            .fillna("")
            .astype(str)
            .str.replace(r"\D", "", regex=True)
        )
    else:
        df["phone_key"] = ""

    # -------------------------
    # LINKEDIN KEY
    # -------------------------
    if "linkedin" in df.columns:
        df["linkedin_key"] = (
            df["linkedin"]
            .fillna("")
            .astype(str)
            .str.lower()
            .str.strip()
        )

    elif "linkedin_url" in df.columns:
        df["linkedin_key"] = (
            df["linkedin_url"]
            .fillna("")
            .astype(str)
            .str.lower()
            .str.strip()
        )

    elif "profile" in df.columns:
        df["linkedin_key"] = (
            df["profile"]
            .fillna("")
            .astype(str)
            .str.lower()
            .str.strip()
        )

    else:
        df["linkedin_key"] = ""

    return df


# =========================
# DUPLICATE DETECTION
# =========================

def find_email_duplicates(df: pd.DataFrame) -> pd.DataFrame:

    if "email_key" not in df.columns:
        return pd.DataFrame()

    return df[df.duplicated(subset=["email_key"], keep=False)]


def find_phone_duplicates(df: pd.DataFrame) -> pd.DataFrame:

    if "phone_key" not in df.columns:
        return pd.DataFrame()

    return df[df.duplicated(subset=["phone_key"], keep=False)]


def find_linkedin_duplicates(df: pd.DataFrame) -> pd.DataFrame:

    if "linkedin_key" not in df.columns:
        return pd.DataFrame()

    return df[df.duplicated(subset=["linkedin_key"], keep=False)]


def find_name_company_duplicates(df: pd.DataFrame) -> pd.DataFrame:

    if "company" not in df.columns:
        return pd.DataFrame()

    return df[
        df.duplicated(subset=["full_name", "company"], keep=False)
    ]


# =========================
# MASTER DUPLICATE VIEW
# =========================

def get_all_duplicates(df: pd.DataFrame) -> pd.DataFrame:

    email_dupes = find_email_duplicates(df)
    phone_dupes = find_phone_duplicates(df)
    linkedin_dupes = find_linkedin_duplicates(df)
    name_company_dupes = find_name_company_duplicates(df)

    combined = pd.concat(
        [email_dupes, phone_dupes, linkedin_dupes, name_company_dupes],
        ignore_index=True
    )

    return combined.drop_duplicates()