from pathlib import Path
import streamlit as st
from utils.data_loader import load_data,filter_data
from utils.helpers import inject_global_css,render_sidebar,render_header,chart_card
from utils.charts import donut,horizontal_bar
ROOT=Path(__file__).resolve().parents[1]; st.set_page_config(page_title="Regional Analysis",layout="wide"); inject_global_css(ROOT/"assets"/"style.css"); f=render_sidebar(ROOT); df=filter_data(load_data(ROOT/"dataset"/"cleaned_retail_data.csv"),f); render_header("Regional Analysis","Sales, profit, and quantity performance by region",df)
a,b=st.columns(2)
with a: chart_card("Sales by Region",donut(df,"Region"))
with b: chart_card("Profit Performance by Region",horizontal_bar(df,"Region","Profit"))
a,b=st.columns(2)
with a: chart_card("Regional Sales Performance",horizontal_bar(df,"Region","Sales"))
with b: chart_card("Quantity by Region",horizontal_bar(df,"Region","Quantity"))
