import streamlit as st

st.set_page_config(
    page_title="Lead Deduplication System",
    layout="wide"
)

st.title("Lead Deduplication Platform")

st.markdown("""
### Features

- Upload lead files
- Clean and standardize records
- Detect duplicates
- Merge duplicate leads
- Generate permanent lead IDs
- Match future uploads incrementally
- Manage master lead database
""")

st.success("Use the sidebar to navigate between pages.")