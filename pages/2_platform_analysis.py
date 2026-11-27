import streamlit as st
import plotly.express as px
from src.page_utils import (
    load_dashboard_data,
    render_global_filters,
    show_table_and_download,
    show_empty_message
)
from src.platform_analysis import get_platform_analysis
from src.visualizations import apply_chart_theme
st.set_page_config(
    page_title="Platform Analysis",
    page_icon="🕹️",
    layout="wide"
)
st.title("🕹️ Platform Analysis")
df = load_dashboard_data()
filtered_df = render_global_filters(df)
if not show_empty_message(filtered_df):
    result = get_platform_analysis(filtered_df)
    top_n = st.slider(
        "Select Number of Platforms",
        min_value=5,
        max_value=31,
        value=15
    )
    top_platforms = result.head(top_n)
    fig = px.bar(
        top_platforms.sort_values("Global_Sales"),
        x="Global_Sales",
        y="Platform",
        orientation="h",
        color="Global_Sales",
        title=f"Top {top_n} Platforms",
        labels={
            "Global_Sales": "Global Sales (Millions)"
        }
    )
    st.plotly_chart(
        apply_chart_theme(fig),
        use_container_width=True
    )
    st.subheader("Platform Sales Table")
    show_table_and_download(
        result,
        "platform_analysis.csv"
    )