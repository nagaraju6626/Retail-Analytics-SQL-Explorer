import streamlit as st

def currency(value):
    return f"${value / 1_000_000:.2f}M" if abs(value) >= 1_000_000 else (f"${value / 1_000:.1f}K" if abs(value) >= 1_000 else f"${value:,.0f}")

def calculate_kpis(df, reference):
    def values(data):
        sales = data.Sales.sum()
        return [sales, data.Profit.sum(), data["Order ID"].nunique(), data.Quantity.sum(), data.Profit.sum() / sales * 100 if sales else 0]
    current, prior = values(df), values(reference)
    labels = ["Total Sales", "Total Profit", "Total Orders", "Total Quantity", "Avg. Profit Margin"]
    icons = ["▣", "◇", "♙", "✥", "♡"]
    colours = ["blue", "green", "purple", "orange", "pink"]
    return [{"label": label, "value": f"{value:.2f}%" if label == "Avg. Profit Margin" else currency(value), "change": (value - old) / abs(old) * 100 if old else 0, "icon": icon, "colour": colour} for label, value, old, icon, colour in zip(labels, current, prior, icons, colours)]

def render_kpi_cards(kpis, df):
    series = df.groupby("Month Start").Sales.sum().tail(36).tolist() or [0]
    low, high = min(series), max(series)
    points = " ".join(f"{i * 3.3:.1f},{36 - (value-low)/(high-low or 1)*28:.1f}" for i, value in enumerate(series))
    for column, item in zip(st.columns(5, gap="medium"), kpis):
        with column:
            direction = "up" if item["change"] >= 0 else "down"
            st.markdown(f'''<article class="kpi-card {item["colour"]}"><div class="kpi-top"><i>{item["icon"]}</i><span>{item["label"]}</span></div><strong>{item["value"]}</strong><div class="kpi-bottom"><b class="{direction}">{'↑' if item["change"] >= 0 else '↓'} {abs(item["change"]):.1f}%</b><span>vs previous year</span></div><svg viewBox="0 0 118 40" preserveAspectRatio="none"><polyline points="{points}" /></svg></article>''', unsafe_allow_html=True)
