import numpy as np
import pandas as pd
from scipy import stats
from statsmodels.formula.api import ols
from statsmodels.stats.anova import anova_lm
from statsmodels.stats.multicomp import pairwise_tukeyhsd
def run_genre_anova(df, alpha=0.05):
    # Use individual game observations
    data = df[
        ["Genre", "Global_Sales"]
    ].dropna().copy()
    data = data[
        np.isfinite(data["Global_Sales"])
    ]
    # Keep groups with at least two observations
    groups = [
        group["Global_Sales"].values
        for _, group in data.groupby("Genre")
        if len(group) >= 2
    ]
    if len(groups) < 2:
        raise ValueError(
            "At least two genres with two observations each are required."
        )
    # One-way ANOVA
    f_stat, p_value = stats.f_oneway(
        *groups
    )
    # Levene's test
    levene_stat, levene_p = stats.levene(
        *groups,
        center="median"
    )
    # Statistical model
    model = ols(
        "Global_Sales ~ C(Genre)",
        data=data
    ).fit()
    anova_table = anova_lm(
        model,
        typ=2
    )
    ss_between = float(
        anova_table.loc[
            "C(Genre)", "sum_sq"
        ]
    )
    ss_error = float(
        anova_table.loc[
            "Residual", "sum_sq"
        ]
    )
    df_between = int(
        anova_table.loc[
            "C(Genre)", "df"
        ]
    )
    df_error = int(
        anova_table.loc[
            "Residual", "df"
        ]
    )
    ss_total = ss_between + ss_error
    ms_error = (
        ss_error / df_error
        if df_error > 0 else np.nan
    )
    # Effect sizes
    eta_squared = (
        ss_between / ss_total
        if ss_total > 0 else np.nan
    )
    omega_squared = (
        (ss_between - df_between * ms_error)
        / (ss_total + ms_error)
        if np.isfinite(ms_error)
        and (ss_total + ms_error) != 0
        else np.nan
    )
    # Welch ANOVA
    try:
        from statsmodels.stats.oneway import anova_oneway
        welch_result = anova_oneway(
            data["Global_Sales"],
            groups=data["Genre"],
            use_var="unequal",
            welch_correction=True
        )
        welch_f = float(
            welch_result.statistic
        )
        welch_p = float(
            welch_result.pvalue
        )
    except Exception:
        welch_f = np.nan
        welch_p = np.nan
    # Kruskal-Wallis test
    try:
        kruskal_stat, kruskal_p = (
            stats.kruskal(*groups)
        )
    except ValueError:
        kruskal_stat = np.nan
        kruskal_p = np.nan
    # Results
    summary = pd.DataFrame([{
        "Genres tested": len(groups),
        "Games included": len(data),
        "F statistic": float(f_stat),
        "p-value": float(p_value),
        "df between": df_between,
        "df within": df_error,
        "Alpha": alpha,
        "Decision": (
            "Reject H0"
            if p_value < alpha
            else "Fail to reject H0"
        ),
        "Levene statistic": float(levene_stat),
        "Levene p-value": float(levene_p),
        "Welch F": welch_f,
        "Welch p-value": welch_p,
        "Kruskal statistic": float(kruskal_stat),
        "Kruskal p-value": float(kruskal_p),
        "Eta-squared": eta_squared,
        "Omega-squared": omega_squared
    }])
    return summary, data, model
def tukey_posthoc(data, alpha=0.05):
    result = pairwise_tukeyhsd(
        endog=data["Global_Sales"],
        groups=data["Genre"],
        alpha=alpha
    )
    return pd.DataFrame(
        result._results_table.data[1:],
        columns=result._results_table.data[0]
    )
def assumption_diagnostics(data, model):
    residuals = model.resid
    # Shapiro-Wilk test
    sample = (
        residuals.iloc[:5000]
        if len(residuals) > 5000
        else residuals
    )
    try:
        shapiro_stat, shapiro_p = (
            stats.shapiro(sample)
        )
    except Exception:
        shapiro_stat = np.nan
        shapiro_p = np.nan
    diagnostics = pd.DataFrame([{
        "Shapiro-Wilk statistic": shapiro_stat,
        "Shapiro-Wilk p-value": shapiro_p,
        "Residual observations tested": len(sample),
        "Independence": (
            "Must be assessed from the study design; "
            "not established by this test."
        )
    }])
    return diagnostics