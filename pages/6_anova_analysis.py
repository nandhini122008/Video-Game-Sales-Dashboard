import streamlit as st
import plotly.express as px
import scipy.stats as stats
from src.page_utils import (
    load_dashboard_data,
    render_global_filters
)
from src.anova_analysis import (run_genre_anova,tukey_posthoc,assumption_diagnostics)
from src.visualizations import apply_chart_theme
from src.export_utils import csv_bytes
st.set_page_config(
    page_title="ANOVA Analysis",
    page_icon="🧪",
    layout="wide"
)
st.title("🧪 ANOVA Analysis")
st.markdown("""
### Research Question
Is the average game-level Global Sales significantly
different across video game genres?

**Null Hypothesis (H0):**
All genre population mean sales are equal.

**Alternative Hypothesis (H1):**
At least one genre population mean sales differs.

**Significance Level:** 0.05
""")
df = load_dashboard_data()
filtered_df = render_global_filters(df)
if filtered_df["Genre"].nunique() < 2:
    st.warning(
        "Select at least two genres to perform ANOVA."
    )
else:
    try:

        summary, data, model = run_genre_anova(
            filtered_df
        )
        st.subheader("ANOVA Results")
        st.dataframe(
            summary,
            use_container_width=True,
            hide_index=True
        )
        result = summary.iloc[0]
        if result["p-value"] < 0.05:
            st.success(
                "Reject H0: There is statistical evidence "
                "that at least one genre mean differs."
            )
        else:
            st.info(
                "Fail to reject H0: The analysis does not "
                "provide sufficient evidence of a difference "
                "in genre means."
            )
        st.subheader("Genre-wise Sales Distribution")
        fig = px.box(
            data,
            x="Genre",
            y="Global_Sales",
            points="outliers",
            title="Global Sales Distribution by Genre"
        )
        st.plotly_chart(
            apply_chart_theme(fig),
            use_container_width=True
        )
        st.subheader("Residual Diagnostics")
        diagnostics = assumption_diagnostics(
            data,
            model
        )
        st.dataframe(
            diagnostics,
            use_container_width=True,
            hide_index=True
        )
        col1, col2 = st.columns(2)
        with col1:
            fig = px.histogram(
                x=model.resid,
                nbins=40,
                title="Residual Histogram",
                labels={
                    "x": "Residual"
                }
            )
            st.plotly_chart(
                apply_chart_theme(fig),
                use_container_width=True
            )
        with col2:
            qq = stats.probplot(
                model.resid,
                dist="norm"
            )
            fig = px.scatter(
                x=qq[0][0],
                y=qq[0][1],
                title="Normal Q-Q Plot",
                labels={
                    "x": "Theoretical Quantiles",
                    "y": "Ordered Residuals"
                }
            )
            st.plotly_chart(
                apply_chart_theme(fig),
                use_container_width=True
            )
        st.subheader("Post-Hoc Analysis")
        if result["p-value"] < 0.05:
            posthoc = tukey_posthoc(data)
            st.dataframe(
                posthoc,
                use_container_width=True,
                hide_index=True
            )
            st.download_button(
                "Download Post-Hoc Results",
                csv_bytes(posthoc),
                "posthoc_results.csv",
                "text/csv"
            )
        else:
            st.info(
                "Tukey post-hoc comparisons are not shown "
                "because the standard ANOVA was not significant."
            )
        st.download_button(
            "Download ANOVA Results",
            csv_bytes(summary),
            "anova_results.csv",
            "text/csv"
        )
        st.markdown("""
### Statistical Interpretation
- Levene's test evaluates equality of group variances.
- Welch ANOVA provides an alternative when variances are unequal.
- Shapiro-Wilk and the Q-Q plot help examine residual normality.
- Independence must be evaluated using the study design.
- Kruskal-Wallis is a rank-based robustness test, not a direct test of equal means.
- Statistical significance does not automatically imply a large practical effect.
""")
    except Exception as error:
        st.error(
            f"ANOVA could not be completed: {error}"
        )