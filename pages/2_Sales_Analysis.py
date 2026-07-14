from pathlib import Path
import streamlit as st
from utils.data_loader import load_data,filter_data
from utils.helpers import inject_global_css,render_sidebar,render_header,chart_card
from utils.charts import monthly_sales_trend,donut,horizontal_bar
ROOT=Path(__file__).resolve().parents[1]; st.set_page_config(page_title="Sales Analysis",layout="wide"); inject_global_css(ROOT/"assets"/"style.css"); f=render_sidebar(ROOT); df=filter_data(load_data(ROOT/"dataset"/"cleaned_retail_data.csv"),f); render_header("Sales Analysis","Trend, region, and category sales performance",df)
a,b=st.columns(2); a and chart_card("Monthly Sales Trend",monthly_sales_trend(df)); b and chart_card("Sales by Region",donut(df,"Region")); a,b=st.columns(2); a and chart_card("Sales by Category",horizontal_bar(df,"Category","Sales")); b and chart_card("Sales by Sub-Category",horizontal_bar(df,"Sub-Category","Sales",10))
