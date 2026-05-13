from pipeline.ingest import load_and_merge_leads
from pipeline.clean import clean_data
from pipeline.dedup import (
    prepare_dedup,
    get_all_duplicates
)
from pipeline.merge import merge_email_duplicates
from pipeline.id_generator import generate_lead_ids
from pipeline.database import (
    save_to_database,
    load_from_database
)
from pipeline.incremental import (
    match_existing_leads,
    split_new_and_existing
)

# ==================================================
# STEP 1 — INITIAL DATABASE CREATION
# ==================================================

print("\n===================================")
print("INITIAL DATABASE LOAD")
print("===================================")

# Load initial dataset
initial_df = load_and_merge_leads("data/initial")

print("\n=== INGESTION COMPLETE ===")
print("Total Rows:", len(initial_df))

# Clean data
initial_df = clean_data(initial_df)

print("\n=== CLEANING COMPLETE ===")

# Prepare dedup keys
initial_df = prepare_dedup(initial_df)

print("\n=== DEDUP KEYS CREATED ===")

# Find duplicates
dupes = get_all_duplicates(initial_df)

print("\n=== DUPLICATES FOUND ===")
print("Duplicate Rows:", len(dupes))

# Merge duplicates
merged_df = merge_email_duplicates(initial_df)

print("\n=== MERGE COMPLETE ===")

print("Rows Before Merge:", len(initial_df))
print("Rows After Merge:", len(merged_df))

# Generate permanent IDs
merged_df = generate_lead_ids(merged_df)

print("\n=== IDS GENERATED ===")

print(
    merged_df[
        ["lead_id", "full_name", "email"]
    ].head(5)
)

# Save master database
save_to_database(merged_df)

print("\n=== DATABASE CREATED ===")


# ==================================================
# STEP 2 — INCREMENTAL UPLOAD PROCESS
# ==================================================

print("\n===================================")
print("INCREMENTAL UPLOAD")
print("===================================")

# Load NEW incoming file
new_df = load_and_merge_leads("data/new")

print("\n=== NEW FILE INGESTED ===")
print("New Rows:", len(new_df))

# Clean new upload
new_df = clean_data(new_df)

# Prepare dedup keys
new_df = prepare_dedup(new_df)

print("\n=== NEW DATA PREPARED ===")

# Load existing master database
existing_db = load_from_database()

print("\n=== EXISTING DATABASE LOADED ===")
print("Existing Rows:", len(existing_db))

# Match new upload against existing DB
matched_df = match_existing_leads(
    new_df,
    existing_db
)

print("\n=== MATCHING COMPLETE ===")

# Split existing vs truly new leads
existing_records, new_records = split_new_and_existing(
    matched_df
)

print("\n=== MATCH RESULTS ===")

print(
    matched_df[
        [
            "email",
            "phone",
            "existing_lead_id",
            "match_source"
        ]
    ].head(10)
)

print("\nEXISTING MATCHES:", len(existing_records))
print("NEW LEADS:", len(new_records))

# ==================================================
# OPTIONAL — GENERATE IDS FOR NEW LEADS
# ==================================================

if len(new_records) > 0:

    print("\n=== GENERATING IDS FOR NEW LEADS ===")

    new_records = generate_lead_ids(
        new_records,
        start_number=200000000
    )

    print(
        new_records[
            ["lead_id", "email"]
        ].head(5)
    )

print("\n===================================")
print("PIPELINE COMPLETE")
print("===================================")