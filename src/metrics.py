import pandas as pd
def overview_metrics(df):
    return {
        "Games": f"{len(df):,}",
        "Platforms": f"{df['Platform'].nunique():,}",
        "Genres": f"{df['Genre'].nunique():,}",
        "Global sales (M)": (
            f"{df['Global_Sales'].sum():,.2f}"
        )
    }
def regional_totals(df):
    regions = {
        "North America": "NA_Sales",
        "Europe": "EU_Sales",
        "Japan": "JP_Sales",
        "Other": "Other_Sales"
    }
    result = []
    for region, column in regions.items():
        result.append({
            "Region": region,
            "Sales": df[column].sum()
        })
    return pd.DataFrame(result)
def top_items(df, category, value, n=10):
    result = (
        df.groupby(category)[value]
        .sum()
        .sort_values(ascending=False)
        .head(n)
        .reset_index()
    )
    return result
def grouped_sales(df, category):
    result = (
        df.groupby(category)["Global_Sales"]
        .sum()
        .reset_index()
        .sort_values(
            "Global_Sales",
            ascending=False
        )
    )
    return result
def yearly_sales(df):
    valid_df = df.dropna(
        subset=["Year"]
    ).copy()
    valid_df["Year"] = (
        valid_df["Year"].astype(int)
    )
    return (
        valid_df.groupby("Year")["Global_Sales"]
        .sum()
        .reset_index()
        .sort_values("Year")
    )