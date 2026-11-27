from src.metrics import grouped_sales
def get_genre_analysis(df):
    result = grouped_sales(
        df,
        "Genre"
    )
    return result.sort_values(
        "Global_Sales",
        ascending=False
    )