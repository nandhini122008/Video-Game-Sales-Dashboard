from src.metrics import grouped_sales
def get_platform_analysis(df):
    result = grouped_sales(
        df,
        "Platform"
    )
    return result.sort_values(
        "Global_Sales",
        ascending=False
    )