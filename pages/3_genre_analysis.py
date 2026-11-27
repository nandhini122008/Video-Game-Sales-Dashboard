import streamlit as st
import plotly.express as px
from src.page_utils import (
    load_dashboard_data,
    render_global_filters,
    show_table_and_download,
    show_empty_message
)
from src.genre_analysis import get_genre_analysis
from src.visualizations import apply_chart_theme
st.set_page_config(
    page_title="Genre Analysis",
    page_icon="🎯",
    layout="wide"
)
st.title("🎯 Genre Analysis")
df = load_dashboard_data()
filtered_df = render_global_filters(df)
if not show_empty_message(filtered_df):
    result = get_genre_analysis(filtered_df)
    col1, col2 = st.columns(2)
    with col1:
        fig = px.bar(
            result,
            x="Genre",
            y="Global_Sales",
            color="Genre",
            title="Global Sales by Genre",
            labels={
                "Global_Sales": "Global Sales (Millions)"
            }
        )
        st.plotly_chart(
            apply_chart_theme(fig),
            use_container_width=True
        )
    with col2:
        fig = px.pie(
            result,
            names="Genre",
            values="Global_Sales",
            hole=0.5,
            title="Genre Contribution"
        )
        st.plotly_chart(
            apply_chart_theme(fig),
            use_container_width=True
        )
    show_table_and_download(
        result,
        "genre_analysis.csv"
    )