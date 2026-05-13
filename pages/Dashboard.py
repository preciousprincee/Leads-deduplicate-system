# pages/dashboard.py

import streamlit as st
import pandas as pd

from pipeline.database import load_from_database


# ==================================================
# PAGE CONFIG
# ==================================================

st.set_page_config(
    page_title="Lead Intelligence Dashboard",
    layout="wide"
)


# ==================================================
# CUSTOM CSS
# ==================================================

st.markdown("""
<style>

/* Main background */
.stApp {
    background-color: #0f172a;
    color: white;
}

/* Metric cards */
.metric-card {
    background: linear-gradient(
        135deg,
        #111827,
        #1e293b
    );

    padding: 20px;

    border-radius: 18px;

    border: 1px solid #334155;

    box-shadow:
        0 4px 20px rgba(0,0,0,0.25);

    transition: 0.3s;
}

.metric-card:hover {
    transform: translateY(-3px);
}

/* Titles */
.dashboard-title {
    font-size: 42px;
    font-weight: 700;
    margin-bottom: 5px;
}

.dashboard-subtitle {
    color: #94a3b8;
    margin-bottom: 30px;
}

/* Section containers */
.section-box {
    background: #111827;

    padding: 20px;

    border-radius: 18px;

    border: 1px solid #334155;

    margin-top: 20px;
}

/* Dataframe styling */
[data-testid="stDataFrame"] {
    border-radius: 12px;
    overflow: hidden;
}

/* Mobile responsiveness */
@media (max-width: 768px) {

    .dashboard-title {
        font-size: 28px;
    }

}

</style>
""", unsafe_allow_html=True)


# ==================================================
# LOAD DATA
# ==================================================

df = load_from_database()

if df is None or df.empty:

    st.warning(
        "No data available yet. "
        "Upload leads first."
    )

    st.stop()


# ==================================================
# HEADER
# ==================================================

st.markdown("""
<div class="dashboard-title">
Lead Intelligence Dashboard
</div>

<div class="dashboard-subtitle">
Real-time analytics for your lead database
</div>
""", unsafe_allow_html=True)


# ==================================================
# SAFE METRIC FUNCTION
# ==================================================

def clean_series(series):

    series = (
        series
        .dropna()
        .astype(str)
        .str.strip()
    )

    series = series[series != ""]

    return series


# ==================================================
# CALCULATE METRICS
# ==================================================

total_records = len(df)

unique_emails = (
    clean_series(df["email"]).nunique()
    if "email" in df.columns
    else 0
)

unique_phones = (
    clean_series(df["phone"]).nunique()
    if "phone" in df.columns
    else 0
)

companies = (
    clean_series(df["company"]).nunique()
    if "company" in df.columns
    else 0
)

countries = (
    clean_series(df["country"]).nunique()
    if "country" in df.columns
    else 0
)


# ==================================================
# METRICS ROW
# ==================================================

col1, col2, col3, col4 = st.columns(4)

with col1:

    st.markdown(f"""
    <div class="metric-card">
        <h4>Total Leads</h4>
        <h1>{total_records:,}</h1>
    </div>
    """, unsafe_allow_html=True)

with col2:

    st.markdown(f"""
    <div class="metric-card">
        <h4>Unique Emails</h4>
        <h1>{unique_emails:,}</h1>
    </div>
    """, unsafe_allow_html=True)

with col3:

    st.markdown(f"""
    <div class="metric-card">
        <h4>Companies</h4>
        <h1>{companies:,}</h1>
    </div>
    """, unsafe_allow_html=True)

with col4:

    st.markdown(f"""
    <div class="metric-card">
        <h4>Countries</h4>
        <h1>{countries:,}</h1>
    </div>
    """, unsafe_allow_html=True)


# ==================================================
# SECOND ROW
# ==================================================

col5, col6 = st.columns([2, 1])

with col5:

    st.markdown("""
    <div class="section-box">
        <h3>Dataset Preview</h3>
    </div>
    """, unsafe_allow_html=True)

    st.dataframe(
        df.head(20),
        use_container_width=True
    )

with col6:

    st.markdown("""
    <div class="section-box">
        <h3>Schema Overview</h3>
    </div>
    """, unsafe_allow_html=True)

    schema_data = []

    for col in df.columns:

        non_null = df[col].notna().sum()

        unique = df[col].nunique()

        schema_data.append({
            "Column": col,
            "Non Null": non_null,
            "Unique": unique
        })

    schema_df = pd.DataFrame(schema_data)

    st.dataframe(
        schema_df,
        use_container_width=True
    )


# ==================================================
# DATA QUALITY SECTION
# ==================================================

st.markdown("""
<div class="section-box">
    <h3>Data Quality Report</h3>
</div>
""", unsafe_allow_html=True)

quality_data = []

for col in df.columns:

    total_nulls = df[col].isna().sum()

    percent_null = (
        total_nulls / len(df)
    ) * 100

    quality_data.append({
        "Column": col,
        "Missing Values": total_nulls,
        "Missing %": round(percent_null, 2)
    })

quality_df = pd.DataFrame(quality_data)

st.dataframe(
    quality_df,
    use_container_width=True
)


# ==================================================
# TOP COUNTRIES
# ==================================================

if "country" in df.columns:

    st.markdown("""
    <div class="section-box">
        <h3>Top Countries</h3>
    </div>
    """, unsafe_allow_html=True)

    country_counts = (
        clean_series(df["country"])
        .value_counts()
        .head(10)
    )

    st.bar_chart(country_counts)