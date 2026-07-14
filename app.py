"""Application entry point for the Retail Sales Analysis platform."""
from pathlib import Path
import streamlit as st
from utils.helpers import inject_global_css, render_sidebar
ROOT = Path(__file__).resolve().parent
st.set_page_config(page_title="Retail Sales Analysis", page_icon="📈", layout="wide", initial_sidebar_state="expanded")
inject_global_css(ROOT / "assets" / "style.css")
render_sidebar(ROOT)
st.markdown('''<section class="landing-hero"><span class="eyebrow">RETAIL INTELLIGENCE PLATFORM</span><h1>Retail Sales Analysis</h1><p>Use the navigation to explore the Power BI dashboard and detailed sales, product, customer, and regional analysis.</p><a class="primary-link" href="/Dashboard">Open dashboard <span>→</span></a></section>''', unsafe_allow_html=True)
st.info("Select **Dashboard** in the sidebar to begin.")
