import streamlit as st
from pipeline.database import load_from_database
from pipeline.dedup import get_all_duplicates

st.title("Duplicate Records")

try:

    df = load_from_database()

    dupes = get_all_duplicates(df)

    st.write("Duplicate Rows:", len(dupes))

    st.dataframe(dupes)

except:
    st.warning("No duplicate data available.")