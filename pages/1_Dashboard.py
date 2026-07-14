from pathlib import Path
import streamlit as st
from utils.data_loader import load_data, filter_data
from utils.helpers import inject_global_css, render_sidebar, render_header, chart_card, render_insights
from utils.metrics import calculate_kpis, render_kpi_cards
from utils.charts import monthly_sales_trend, donut, horizontal_bar

ROOT = Path(__file__).resolve().parents[1]
st.set_page_config(page_title="Dashboard | Retail Sales", layout="wide", page_icon="🛒", initial_sidebar_state="expanded")
inject_global_css(ROOT / "assets" / "style.css")
filters = render_sidebar(ROOT)
raw = load_data(ROOT / "dataset" / "cleaned_retail_data.csv")
df = filter_data(raw, filters)
reference = raw[raw["Order Date"] < df["Order Date"].min()] if not df.empty else raw.iloc[0:0]

render_header("Retail Sales Analysis Dashboard", "Explore sales trends, profits, and key business insights.", df)
if df.empty:
    st.warning("No records match the selected filters.")
    st.stop()

render_kpi_cards(calculate_kpis(df, reference), df)
left, right = st.columns([1.62, 1.08], gap="medium")
with left:
    chart_card("Sales Trend Over Time", monthly_sales_trend(df))
with right:
    chart_card("Sales by Region", donut(df, "Region", height=330))

first, second, third = st.columns(3, gap="medium")
with first:
    chart_card("Sales by Category", horizontal_bar(df, "Category", "Sales", height=280))
with second:
    chart_card("Top 5 Customers by Sales", horizontal_bar(df, "Customer Name", "Sales", limit=5, height=280))
with third:
    chart_card("Top 5 Products by Profit", horizontal_bar(df, "Product Name", "Profit", limit=5, height=280))
render_insights(df)
