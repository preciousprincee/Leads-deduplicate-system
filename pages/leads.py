# pages/leads.py

import streamlit as st

from pipeline.database import (
    load_from_database
)


# ==================================================
# PAGE TITLE
# ==================================================

st.title("Master Leads Database")


# ==================================================
# LOAD DATABASE
# ==================================================

df = load_from_database()


# ==================================================
# EMPTY DATABASE CHECK
# ==================================================

if df is None or df.empty:

    st.warning(
        "No leads database available."
    )

    st.stop()


# ==================================================
# SEARCH BAR
# ==================================================

search = st.text_input(
    "Search Leads"
)


# ==================================================
# FILTER DATA
# ==================================================

if search:

    filtered = df[

        df.astype(str)

        .apply(

            lambda row:

            row.str.contains(
                search,
                case=False,
                na=False
            ).any(),

            axis=1
        )
    ]

    st.write(
        f"Results Found: {len(filtered)}"
    )

    st.dataframe(
        filtered,
        use_container_width=True
    )

else:

    st.write(
        f"Total Leads: {len(df)}"
    )

    st.dataframe(
        df,
        use_container_width=True
    )