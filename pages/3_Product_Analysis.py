from pathlib import Path
import streamlit as st
from utils.data_loader import load_data,filter_data
from utils.helpers import inject_global_css,render_sidebar,render_header,chart_card
from utils.charts import donut,horizontal_bar
ROOT=Path(__file__).resolve().parents[1]; st.set_page_config(page_title="Product Analysis",layout="wide"); inject_global_css(ROOT/"assets"/"style.css"); f=render_sidebar(ROOT); df=filter_data(load_data(ROOT/"dataset"/"cleaned_retail_data.csv"),f); render_header("Product Analysis","Category, sub-category, and product performance",df)
a,b=st.columns(2); a and chart_card("Sales Distribution by Category",donut(df,"Category")); b and chart_card("Profit by Category",horizontal_bar(df,"Category","Profit")); a,b=st.columns(2); a and chart_card("Top 10 Products by Sales",horizontal_bar(df,"Product Name","Sales",10,420)); b and chart_card("Top 10 Products by Profit",horizontal_bar(df,"Product Name","Profit",10,420))
