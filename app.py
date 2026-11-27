import streamlit as st
import plotly.express as px
from src.page_utils import load_dashboard_data, render_global_filters
from src.metrics import (
    overview_metrics,
    regional_totals,
    top_items
)
from src.visualizations import apply_chart_theme
st.set_page_config(
    page_title="Video Game Global Sales Dashboard",
    page_icon="🎮",
    layout="wide"
)
st.title("🎮 Video Game Global Sales Dashboard")
st.caption(
    "Explore video game sales across regions, platforms, "
    "genres, publishers and years."
)
# Load dataset
df = load_dashboard_data()
if df is None:
    st.stop()
# Global filters
filtered_df = render_global_filters(df)
if filtered_df.empty:
    st.warning("No data available for the selected filters.")
    st.stop()
# KPI metrics
st.subheader("Market Overview")
metrics = overview_metrics(filtered_df)
col1, col2, col3, col4 = st.columns(4)
col1.metric("Total Games", metrics["Games"])
col2.metric("Platforms", metrics["Platforms"])
col3.metric("Genres", metrics["Genres"])
col4.metric("Global Sales (Millions)", metrics["Global sales (M)"])
st.divider()
# Regional sales chart
left, right = st.columns(2)
with left:
    st.subheader("Regional Sales Distribution")
    region_data = regional_totals(filtered_df)
    fig = px.pie(
        region_data,
        names="Region",
        values="Sales",
        hole=0.5,
        title="Sales by Region"
    )
    st.plotly_chart(
        apply_chart_theme(fig),
        use_container_width=True
    )
# Top games chart
with right:
    st.subheader("Top 10 Best-Selling Games")
    top_games = top_items(
        filtered_df,
        "Name",
        "Global_Sales",
        10
    )
    fig = px.bar(
        top_games.sort_values("Global_Sales"),
        x="Global_Sales",
        y="Name",
        orientation="h",
        title="Top 10 Games",
        labels={
            "Global_Sales": "Global Sales (Millions)",
            "Name": "Game Name"
        }
    )
    st.plotly_chart(
        apply_chart_theme(fig),
        use_container_width=True
    )
# Genre analysis
st.subheader("Global Sales by Genre")
genre_data = (
    filtered_df.groupby("Genre")["Global_Sales"]
    .sum()
    .reset_index()
    .sort_values("Global_Sales", ascending=False)
)
fig = px.bar(
    genre_data,
    x="Genre",
    y="Global_Sales",
    color="Genre",
    title="Genre-wise Global Sales"
)
st.plotly_chart(
    apply_chart_theme(fig),
    use_container_width=True
)
st.caption(
    "Note: Sales values represent millions of game units, "
    "not revenue or profit."
)