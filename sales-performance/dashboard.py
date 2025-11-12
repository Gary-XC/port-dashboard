import streamlit as st

from queries import *
from connection import *
from KPI import *


st.title("Sales Performance Dashboard ")

# Filters
with st.container():
    col1, col2, col3 = st.columns([1, 1, 2])
    min_date, max_date = get_date_range()
    start_date = col1.date_input("Start Date", min_date)
    end_date = col2.date_input("End Date", max_date)
    categories = get_unique_categories()
    category = col3.selectbox("Category", ["All Categories"] + categories)

# Metrics
st.header("Key Metrics")
stats = get_dashboard_stats(start_date, end_date, category)
    
if start_date > end_date: # type: ignore
    st.error("End Date must be on or after Start Date.")
    st.stop()

if stats is None:
    st.warning("No data returned for this range/category.")
    st.stop()

total_revenue, total_orders, avg_order_value, top_category = stats or (0, 0, 0, "N/A")

# --- show metrics ---------------------------------------------------------
m1, m2, m3 = st.columns(3)
m1.metric("Total Revenue", f"${(total_revenue or 0):,.2f}")
m2.metric("Total Orders", f"{(total_orders or 0):,}")
m3.metric("Avg Order Value", f"${(avg_order_value or 0):,.2f}")

st.caption(f"Top Category: **{top_category or 'N/A'}**")

st.subheader("Revenue Over Time")
df_line = get_plot_data(start_date, end_date, category)
if df_line.empty:
    st.info("No data for this selection.")
else:
    st.line_chart(df_line, x="date", y="revenue")  # simple Streamlit chart

st.subheader("Revenue by Category")
df_cat = get_revenue_by_category(start_date, end_date, category)
if df_cat.empty:
    st.info("No category data.")
else:
    st.bar_chart(df_cat, x="categories", y="revenue")

st.subheader("Top 10 Products by Revenue")
df_top = get_top_products(start_date, end_date, category)
if df_top.empty:
    st.info("No product data.")
else:
    st.dataframe(df_top)