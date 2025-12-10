import streamlit as st
import pandas as pd
import numpy as np

st.set_page_config(
    page_title="OGX Performance Dashboard",
    layout="wide",
)

st.title("🌍 OGX Performance Dashboard ")

# --------------------------
# Fake Data (You can edit it)
# --------------------------
data = {
    "Month": ["Jan", "Feb", "Mar", "Apr", "May", "Jun"],
    "Leads": [60, 75, 80, 90, 110, 120],
    "Applications": [20, 30, 35, 40, 50, 55],
    "Approvals": [10, 18, 20, 22, 30, 35],
    "Realizations": [5, 12, 14, 16, 22, 28],
}

df = pd.DataFrame(data)

# Conversion Rate
df["Conversion Rate (%)"] = round((df["Approvals"] / df["Applications"]) * 100, 1)

# Latest month (for KPI cards)
latest = df.iloc[-1]

# --------------------------
# KPI Cards
# --------------------------
st.subheader("📌 Key Performance Indicators")

col1, col2, col3, col4, col5 = st.columns(5)

col1.metric("Leads Generated", latest["Leads"])
col2.metric("Applications", latest["Applications"])
col3.metric("Approvals", latest["Approvals"])
col4.metric("Realizations", latest["Realizations"])
col5.metric("Conversion Rate", f"{latest['Conversion Rate (%)']}%")

# --------------------------
# Charts
# --------------------------
st.subheader("📊 KPI Trends Over Time")

tab1, tab2, tab3, tab4, tab5 = st.tabs(
    ["Leads", "Applications", "Approvals", "Realizations", "Conversion Rate"]
)

with tab1:
    st.line_chart(df[["Month", "Leads"]].set_index("Month"))

with tab2:
    st.line_chart(df[["Month", "Applications"]].set_index("Month"))

with tab3:
    st.line_chart(df[["Month", "Approvals"]].set_index("Month"))

with tab4:
    st.line_chart(df[["Month", "Realizations"]].set_index("Month"))

with tab5:
    st.line_chart(df[["Month", "Conversion Rate (%)"]].set_index("Month"))

# --------------------------
# Data Table
# --------------------------
st.subheader("📄 Detailed Monthly Data")
st.dataframe(df)

