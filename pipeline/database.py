import sqlite3
import pandas as pd
import os


# ==================================================
# DATABASE CONFIG
# ==================================================

DEFAULT_DB = "leads.db"

DEFAULT_TABLE = "master_leads"


# ==================================================
# MASTER DATABASE SCHEMA
# ==================================================

MASTER_COLUMNS = [
    "lead_id",
    "first_name",
    "last_name",
    "full_name",
    "email",
    "phone",
    "company",
    "job_title",
    "country",
    "linkedin_url",
    "source_file",
    "email_key",
    "phone_key",
    "linkedin_key"
]


# ==================================================
# CONNECT TO DATABASE
# ==================================================

def create_connection(db_name=DEFAULT_DB):

    conn = sqlite3.connect(db_name)

    return conn


# ==================================================
# ALIGN DATAFRAME TO MASTER SCHEMA
# ==================================================

def align_to_schema(df: pd.DataFrame) -> pd.DataFrame:
    """
    Ensure incoming dataframe matches
    the master database schema.
    """

    # Add missing columns
    for column in MASTER_COLUMNS:

        if column not in df.columns:

            df[column] = None

    # Keep only master columns
    df = df[MASTER_COLUMNS]

    return df


# ==================================================
# SAVE DATAFRAME TO DATABASE
# ==================================================

def save_to_database(
    df: pd.DataFrame,
    table_name: str = DEFAULT_TABLE,
    db_name: str = DEFAULT_DB
):

    # Ensure folder exists
    os.makedirs(
        os.path.dirname(db_name) or ".",
        exist_ok=True
    )

    # Align dataframe schema
    df = align_to_schema(df)

    conn = create_connection(db_name)

    # APPEND instead of replace
    df.to_sql(
        table_name,
        conn,
        if_exists="append",
        index=False
    )

    conn.commit()

    conn.close()

    print(
        f"✅ Data saved to table: "
        f"{table_name} in {db_name}"
    )


# ==================================================
# LOAD DATA FROM DATABASE
# ==================================================

def load_from_database(
    table_name: str = DEFAULT_TABLE,
    db_name: str = DEFAULT_DB
):

    # Database doesn't exist yet
    if not os.path.exists(db_name):

        print("⚠️ Database file not found")

        return pd.DataFrame(
            columns=MASTER_COLUMNS
        )

    try:

        conn = create_connection(db_name)

        query = f"SELECT * FROM {table_name}"

        df = pd.read_sql(query, conn)

        conn.close()

        # Ensure schema consistency
        df = align_to_schema(df)

        return df

    except Exception as e:

        print(f"❌ Database load error: {e}")

        return pd.DataFrame(
            columns=MASTER_COLUMNS
        )