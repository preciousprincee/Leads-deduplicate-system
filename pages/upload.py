import streamlit as st
import pandas as pd

from pipeline.clean import clean_data

from pipeline.dedup import (
    prepare_dedup,
    get_all_duplicates
)

from pipeline.merge import (
    merge_email_duplicates
)

from pipeline.id_generator import (
    generate_lead_ids
)

from pipeline.database import (
    save_to_database,
    load_from_database
)

from pipeline.incremental import (
    match_existing_leads,
    split_new_and_existing
)

# ==================================================
# PAGE CONFIG
# ==================================================

st.title("Lead Upload Pipeline")

st.write(
    "Upload lead files, clean records, "
    "detect duplicates, match against "
    "existing database, and generate "
    "permanent lead IDs."
)

# ==================================================
# FILE UPLOAD
# ==================================================

uploaded_file = st.file_uploader(
    "Upload CSV File",
    type=["csv"]
)

# ==================================================
# MAIN PIPELINE
# ==================================================

if uploaded_file is not None:

    # ==================================================
    # LOAD CSV
    # ==================================================

    df = pd.read_csv(
        uploaded_file,
        sep=None,
        engine="python"
    )

    #st.write(df.columns.tolist())

    # Standardize column names
    df.columns = (
        df.columns
        .str.strip()
        .str.lower()
        .str.replace(" ", "_")
    )

    # ==================================================
    # PRIORITY-BASED COLUMN DETECTION
    # ==================================================

    COLUMN_PRIORITY = [

        (
            "email",
            ["email"]
        ),

        (
            "phone",
            ["phone", "mobile", "cell"]
        ),

        (
            "linkedin_url",
            ["linkedin"]
        ),

        (
            "first_name",
            ["first_name", "firstname", "given_name"]
        ),

        (
            "last_name",
            ["last_name", "lastname", "surname"]
        ),

        (
            "company",
            ["company", "organization", "business"]
        ),

        (
            "country",
            ["country", "nation"]
        )
    ]


    # ==================================================
    # SAFE COLUMN DETECTION
    # ==================================================

    rename_dict = {}

    # Track already assigned canonical columns
    assigned_columns = set()

    for column in df.columns:

        clean_column = column.lower()

        matched = False

        for standard_name, keywords in COLUMN_PRIORITY:

            # Skip if canonical name already assigned
            if standard_name in assigned_columns:
                continue

            if matched:
                break

            for keyword in keywords:

                if keyword in clean_column:

                    rename_dict[column] = standard_name

                    assigned_columns.add(standard_name)

                    matched = True

                    break


    # ==================================================
    # APPLY RENAME
    # ==================================================

    df.rename(
        columns=rename_dict,
        inplace=True
    )


    st.subheader("Raw Uploaded Data")

    st.write("Rows:", len(df))

    st.dataframe(df.head(10))
    # ==================================================
    # REQUIRED COLUMN VALIDATION
    # ==================================================

    required_columns = ["email"]

    missing_columns = [
        col for col in required_columns
        if col not in df.columns
    ]

    if missing_columns:

        st.error(
            f"Missing required columns: {missing_columns}"
        )

        st.stop()

    # ==================================================
    # CLEANING
    # ==================================================

    df = clean_data(df)

    st.subheader("Cleaned Data")

    st.dataframe(df.head(10))

    # ==================================================
    # DEDUP PREPARATION
    # ==================================================

    df = prepare_dedup(df)

    st.subheader("Dedup Keys Created")

    preview_columns = [
        col for col in [
            "full_name",
            "email_key",
            "phone_key",
            "linkedin_key"
        ]
        if col in df.columns
    ]

    st.dataframe(df[preview_columns].head(10))

    # ==================================================
    # DUPLICATE DETECTION
    # ==================================================

    dupes = get_all_duplicates(df)

    st.subheader("Detected Duplicates")

    st.write("Duplicate Rows:", len(dupes))

    st.dataframe(dupes.head(20))

    # ==================================================
    # MERGE DUPLICATES
    # ==================================================

    merged_df = merge_email_duplicates(df)

    st.subheader("Merged Dataset")

    st.write("Rows After Merge:", len(merged_df))

    st.dataframe(merged_df.head(20))

    # ==================================================
    # LOAD EXISTING DATABASE
    # ==================================================

    existing_db = load_from_database()

    st.subheader("Existing Database")

    st.write("Existing Rows:", len(existing_db))

    # ==================================================
    # MATCH AGAINST EXISTING DATABASE
    # ==================================================

    matched_df = match_existing_leads(
        merged_df,
        existing_db
    )

    st.subheader("Incremental Matching")

    match_columns = [
        col for col in [
            "email",
            "phone",
            "existing_lead_id",
            "match_source"
        ]
        if col in matched_df.columns
    ]

    st.dataframe(
        matched_df[match_columns].head(20)
    )

    # ==================================================
    # SPLIT EXISTING VS NEW RECORDS
    # ==================================================

    existing_records, new_records = (
        split_new_and_existing(matched_df)
    )

    st.subheader("Match Summary")

    st.write("Existing Matches:", len(existing_records))
    st.write("Truly New Leads:", len(new_records))

    # ==================================================
    # GENERATE IDS ONLY FOR NEW LEADS
    # ==================================================

    if len(new_records) > 0:

        new_records = generate_lead_ids(
            new_records,
            existing_db
        )

        st.subheader("New Leads With IDs")

        id_preview_columns = [
            col for col in [
                "lead_id",
                "full_name",
                "email",
                "phone"
            ]
            if col in new_records.columns
        ]

        st.dataframe(new_records[id_preview_columns].head(20))

    else:

        st.info("No new leads detected.")

    # ==================================================
    # SAVE ONLY NEW LEADS
    # ==================================================

    if st.button("Save New Leads to Database"):

        if len(new_records) > 0:

            save_to_database(new_records)

            st.success(
                f"{len(new_records)} new leads saved successfully."
            )

        else:

            st.warning("No new leads to save.")

    # ==================================================
    # DOWNLOAD CLEAN DATA
    # ==================================================

    st.subheader("Download Processed Leads")

    download_df = (
        new_records
        if len(new_records) > 0
        else merged_df
    )

    csv = download_df.to_csv(index=False)

    st.download_button(
        label="Download CSV",
        data=csv,
        file_name="processed_leads.csv",
        mime="text/csv"
    )