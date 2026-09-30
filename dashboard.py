import streamlit as st
import pandas as pd

st.set_page_config(page_title="Mutual Fund Analytics", layout="wide")

st.title("📊 Mutual Fund Analytics Dashboard")

# Load data
df = pd.read_csv("data/processed/07_scheme_performance.csv")

# Clean column names
df.columns = df.columns.str.strip().str.replace(" ", "_")

# Sidebar
st.sidebar.header("🔍 Dashboard Filters")

# Show only numeric columns for sorting
numeric_cols = df.select_dtypes(include="number").columns.tolist()

column = st.sidebar.selectbox(
    "Select Performance Metric",
    numeric_cols,
    index=numeric_cols.index("return_5yr_pct") if "return_5yr_pct" in numeric_cols else 0
)

top_data = df.sort_values(by=column, ascending=False).head(10)

# Metrics
c1, c2, c3 = st.columns(3)

c1.metric("Total Funds", len(df))
c2.metric("Fund Houses", df["fund_house"].nunique())
c3.metric("Categories", df["category"].nunique())

st.divider()

# Top funds table
st.subheader(f"🏆 Top 10 Funds by {column}")

st.dataframe(
    top_data[
        [
            "scheme_name",
            "fund_house",
            "category",
            column
        ]
    ],
    use_container_width=True,
)

# Chart
st.subheader(f"📈 {column} Comparison")

chart = top_data.set_index("scheme_name")[[column]]

st.bar_chart(chart)

# Raw data
with st.expander("📄 View Complete Dataset"):
    st.dataframe(df, use_container_width=True)