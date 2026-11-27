from src.metrics import grouped_sales
def get_publisher_analysis(df, top_n=20):
    result = grouped_sales(
        df,
        "Publisher"
    )
    return result.head(top_n)