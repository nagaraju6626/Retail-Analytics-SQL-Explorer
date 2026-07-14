from pathlib import Path
import streamlit as st

def inject_global_css(path: Path):
    # Inject the project's stylesheet without globally altering layout spacing.
    st.markdown(f"<style>{path.read_text(encoding='utf-8')}</style>", unsafe_allow_html=True)

def render_sidebar(root):
    from utils.data_loader import load_data
    data = load_data(root / "dataset" / "cleaned_retail_data.csv")
    with st.sidebar:
        st.markdown('<div class="brand"><div class="cart">🛒</div><div><b>Retail Sales</b><span>Analysis</span></div></div><div class="filter-heading">⌕ &nbsp; FILTERS</div>', unsafe_allow_html=True)
        dates = st.date_input("Select Date Range", value=(data["Order Date"].min().date(), data["Order Date"].max().date()), min_value=data["Order Date"].min().date(), max_value=data["Order Date"].max().date())
        if not isinstance(dates, tuple) or len(dates) != 2: dates = (data["Order Date"].min().date(), data["Order Date"].max().date())
        filters = {"date_range": dates, "regions": st.multiselect("Select Region", sorted(data.Region.unique()), placeholder="All"), "categories": st.multiselect("Select Category", sorted(data.Category.unique()), placeholder="All"), "segments": st.multiselect("Select Segment", sorted(data.Segment.unique()), placeholder="All"), "years": st.multiselect("Select Year", sorted(data.Year.unique()), placeholder="All", format_func=str)}
        st.button("♧  Apply Filters", type="primary", use_container_width=True)
        st.markdown("<div class='about-card'><b>▥ &nbsp; ABOUT PROJECT</b><p>This dashboard provides insights into retail sales performance across regions, categories, customers, and time.</p><p>Built with <strong>♥</strong> using Streamlit</p></div>", unsafe_allow_html=True)
    st.session_state.filters = filters
    return filters

def active_filters(): return st.session_state.get("filters", {})
def render_header(title, subtitle, data):
    left, right = st.columns([5, 1])
    # Add internal left padding to the header container so the title has breathing room.
    with left:
        # Add internal left padding and a small top padding so the header block moves downward.
        st.markdown(
            f"<div class='page-heading' style='padding-left:28px;padding-top:24px;'><h1><span>☰</span>{title}</h1><p>{subtitle}</p></div>",
            unsafe_allow_html=True,
        )
    with right:
        # Match the header top offset so the download button stays vertically aligned with the title.
        st.markdown("<div style='padding-top:24px'></div>", unsafe_allow_html=True)
        st.download_button("⇩  Download Report", data.to_csv(index=False).encode(), "filtered_retail_sales.csv", "text/csv", use_container_width=True)
def chart_card(title, figure):
    st.markdown(f"<div class='chart-shell'><div class='chart-title'>{title}<span>⋮</span></div>", unsafe_allow_html=True)
    st.plotly_chart(figure, use_container_width=True, config={"displaylogo": False})
    st.markdown("</div>", unsafe_allow_html=True)
def render_insights(data):
    if data.empty: st.warning("No records match the selected filters."); return
    region=data.groupby("Region").Sales.sum().idxmax(); category=data.groupby("Category").Sales.sum().idxmax()
    st.markdown(f"<div class='insight-bar'>💡 <b>Insights:</b> The {region} region generates the highest sales. {category} is the top performing category. Focus on high-profit products and top customers for growth.</div>", unsafe_allow_html=True)
