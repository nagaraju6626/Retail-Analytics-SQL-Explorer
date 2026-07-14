from pathlib import Path
import streamlit as st
from utils.data_loader import load_data,filter_data
from utils.helpers import inject_global_css,render_sidebar,render_header,chart_card
from utils.charts import donut,horizontal_bar
ROOT=Path(__file__).resolve().parents[1]; st.set_page_config(page_title="Customer Analysis",layout="wide"); inject_global_css(ROOT/"assets"/"style.css"); f=render_sidebar(ROOT); df=filter_data(load_data(ROOT/"dataset"/"cleaned_retail_data.csv"),f); render_header("Customer Analysis","Segment performance and highest-value customers",df)
a,b=st.columns(2)
with a: chart_card("Sales by Customer Segment",horizontal_bar(df,"Segment","Sales"))
with b: chart_card("Customer Segment Distribution",donut(df,"Segment"))
a,b=st.columns(2)
with a: chart_card("Top 10 Customers by Sales",horizontal_bar(df,"Customer Name","Sales",10,420))
with b: chart_card("Top 10 Customers by Profit",horizontal_bar(df,"Customer Name","Profit",10,420))
