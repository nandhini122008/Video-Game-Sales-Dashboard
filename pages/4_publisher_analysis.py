import streamlit as st
import plotly.express as px
from src.page_utils import (
    load_dashboard_data,
    render_global_filters,
    show_table_and_download,
    show_empty_message
)
from src.publisher_analysis import get_publisher_analysis
from src.visualizations import apply_chart_theme
st.set_page_config(
    page_title="Publisher Analysis",
    page_icon="🏢",
    layout="wide"
)
st.title("🏢 Publisher Analysis")
df = load_dashboard_data()
filtered_df = render_global_filters(df)
if not show_empty_message(filtered_df):
    top_n = st.slider(
        "Number of Top Publishers",
        5,
        50,
        20
    )
    result = get_publisher_analysis(
        filtered_df,
        top_n
    )
    fig = px.bar(
        result.sort_values("Global_Sales"),
        x="Global_Sales",
        y="Publisher",
        orientation="h",
        color="Global_Sales",
        title=f"Top {top_n} Publishers",
        labels={
            "Global_Sales": "Global Sales (Millions)"
        }
    )
    st.plotly_chart(
        apply_chart_theme(fig),
        use_container_width=True
    )
    show_table_and_download(
        result,
        "publisher_analysis.csv"
    )