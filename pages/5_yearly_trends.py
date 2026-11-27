import streamlit as st
import plotly.express as px
from src.page_utils import (
    load_dashboard_data,
    render_global_filters,
    show_table_and_download,
    show_empty_message
)
from src.yearly_analysis import get_yearly_analysis
from src.insights import trend_message
from src.visualizations import apply_chart_theme
st.set_page_config(
    page_title="Yearly Trends",
    page_icon="📈",
    layout="wide"
)
st.title("📈 Yearly Sales Trends")
df = load_dashboard_data()
filtered_df = render_global_filters(df)
if not show_empty_message(filtered_df):
    result = get_yearly_analysis(filtered_df)
    if result.empty:
        st.warning(
            "No valid release-year records are available."
        )
    else:
        fig = px.line(
            result,
            x="Year",
            y="Global_Sales",
            markers=True,
            title="Global Sales Across Years",
            labels={
                "Global_Sales": "Global Sales (Millions)"
            }
        )
        st.plotly_chart(
            apply_chart_theme(fig),
            use_container_width=True
        )
        st.info(
            trend_message(result)
        )
        show_table_and_download(
            result,
            "yearly_analysis.csv"
        )
st.caption(
    "Games with missing release years are excluded "
    "from this analysis only."
)