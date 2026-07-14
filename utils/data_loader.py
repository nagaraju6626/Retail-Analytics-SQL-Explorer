from pathlib import Path
import pandas as pd
import streamlit as st
@st.cache_data(show_spinner="Loading retail data…")
def load_data(path: str | Path) -> pd.DataFrame:
    df = pd.read_csv(path, parse_dates=["Order Date", "Ship Date"])
    for c in ["Sales","Profit","Quantity","Discount","Year","Month"]: df[c] = pd.to_numeric(df[c], errors="coerce").fillna(0)
    df["Month Start"] = df["Order Date"].dt.to_period("M").dt.to_timestamp()
    return df
def filter_data(df: pd.DataFrame, filters: dict) -> pd.DataFrame:
    start, end = filters["date_range"]; result = df[df["Order Date"].between(pd.Timestamp(start), pd.Timestamp(end))].copy()
    for col, key in [("Region","regions"),("Category","categories"),("Segment","segments"),("Year","years")]:
        if filters[key]: result = result[result[col].isin(filters[key])]
    return result
