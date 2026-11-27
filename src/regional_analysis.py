from src.metrics import regional_totals
def get_regional_analysis(df):
    result = regional_totals(df)
    total_sales = result["Sales"].sum()
    if total_sales > 0:
        result["Share (%)"] = (
            result["Sales"] / total_sales * 100
        ).round(2)
    else:
        result["Share (%)"] = 0
    return result.sort_values(
        "Sales",
        ascending=False
    )