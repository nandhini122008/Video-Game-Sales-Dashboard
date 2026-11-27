import streamlit as st
import plotly.express as px
from src.page_utils import (
    load_dashboard_data,
    render_global_filters,
    show_table_and_download,
    show_empty_message
)
from src.regional_analysis import get_regional_analysis
from src.visualizations import apply_chart_theme
st.set_page_config(
    page_title="Regional Analysis",
    page_icon="🌍",
    layout="wide"
)
st.title("🌍 Regional Sales Analysis")
df = load_dashboard_data()
filtered_df = render_global_filters(df)
if not show_empty_message(filtered_df):
    result = get_regional_analysis(filtered_df)
    col1, col2 = st.columns(2)
    with col1:
        fig = px.bar(
            result,
            x="Region",
            y="Sales",
            color="Region",
            title="Sales by Region",
            labels={
                "Sales": "Sales (Millions)"
            }
        )
        st.plotly_chart(
            apply_chart_theme(fig),
            use_container_width=True
        )
    with col2:
        fig = px.pie(
            result,
            names="Region",
            values="Sales",
            hole=0.5,
            title="Regional Sales Share"
        )
        st.plotly_chart(
            apply_chart_theme(fig),
            use_container_width=True
        )
    st.subheader("Regional Sales Summary")
    show_table_and_download(
        result,
        "regional_analysis.csv"
    )