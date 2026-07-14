"""SQL Query Explorer for saved Retail Sales Analysis queries."""
from __future__ import annotations

import re
import sqlite3
from pathlib import Path

import pandas as pd
import streamlit as st

from utils.data_loader import filter_data, load_data
from utils.header import page_header
from utils.helpers import inject_global_css, render_sidebar

ROOT = Path(__file__).resolve().parents[1]
SQL_FILE = ROOT / "sql_queries" / "Retail_Sales_Analysis_SQL.sql"


@st.cache_data(show_spinner=False)
def load_queries(sql_path: str) -> list[dict[str, str]]:
    """Load named SQL statements from the saved retail query file."""
    text = Path(sql_path).read_text(encoding="utf-8")
    chunks = re.split(r"(?=--\s*Query\s+\d+\s*:)", text)
    queries = []
    for chunk in chunks:
        match = re.match(r"--\s*Query\s+\d+\s*:\s*(.+?)\r?\n(.*)", chunk, re.DOTALL)
        if not match:
            continue
        name, statement = match.groups()
        statement = statement.strip()
        if statement:
            queries.append({"name": name.strip(), "description": f"Returns the saved retail analysis result for {name.strip().lower()}.", "sql": statement})
    return queries


def run_query(statement: str, data: pd.DataFrame) -> pd.DataFrame:
    """Execute one query against the active retail dataset in an isolated SQLite database."""
    with sqlite3.connect(":memory:") as connection:
        data.to_sql("cleaned_retail_data", connection, index=False, if_exists="replace")
        return pd.read_sql_query(statement, connection)


def show_query_result(query: dict[str, str], data: pd.DataFrame) -> None:
    """Display SQL source, execution feedback, and returned rows."""
    st.markdown(f"<div class='chart-shell'><div class='chart-title'>{query['name']}<span>✓</span></div>", unsafe_allow_html=True)
    st.caption(query["description"])
    st.code(query["sql"], language="sql")
    try:
        result = run_query(query["sql"], data)
        st.success(f"Query executed successfully — {len(result):,} row(s) returned.")
        st.dataframe(result, use_container_width=True, hide_index=True)
    except (sqlite3.Error, ValueError) as error:
        st.error(f"Query execution failed: {error}")
    st.markdown("</div>", unsafe_allow_html=True)


st.set_page_config(page_title="SQL Analysis | Retail Sales", page_icon="🗄️", layout="wide", initial_sidebar_state="expanded")
inject_global_css(ROOT / "assets" / "style.css")
filters = render_sidebar(ROOT)
data = filter_data(load_data(ROOT / "dataset" / "cleaned_retail_data.csv"), filters)
queries = load_queries(str(SQL_FILE))

page_header("SQL Analysis", "Explore and execute saved Retail Sales Analysis queries.")

if not queries:
    st.error("No saved SQL queries were found in Retail_Sales_Analysis_SQL.sql.")
    st.stop()

query_names = [query["name"] for query in queries]
selected_name = st.selectbox("Select SQL Query", query_names)
selected_query = queries[query_names.index(selected_name)]

st.markdown("<div class='chart-shell'><div class='chart-title'>Selected Query</div>", unsafe_allow_html=True)
st.markdown(f"**Query Name:** {selected_query['name']}")
st.markdown(f"**Description:** {selected_query['description']}")
st.code(selected_query["sql"], language="sql")
execute_column, all_column, _ = st.columns([1, 1, 4])
with execute_column:
    execute_selected = st.button("▶  Execute Query", type="primary", use_container_width=True)
with all_column:
    execute_all = st.button("↻  Run All Queries", use_container_width=True)
st.markdown("</div>", unsafe_allow_html=True)

if execute_selected:
    show_query_result(selected_query, data)

if execute_all:
    st.success(f"Running all {len(queries)} saved queries against the active dataset.")
    for query in queries:
        show_query_result(query, data)
