REGION_COLORS = {
    "North America": "#3B82F6",
    "Europe": "#A78BFA",
    "Japan": "#22D3EE",
    "Other": "#F59E0B"
}
def apply_chart_theme(fig):
    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(
            color="#E5E7EB"
        ),
        margin=dict(
            l=20,
            r=20,
            t=55,
            b=20
        ),
        title_font_size=20
    )
    return fig