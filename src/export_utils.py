import pandas as pd
def csv_bytes(df):
    return df.to_csv(index=False).encode("utf-8")
def top_category_message(
    summary,
    category_column,
    value_column
):
    if summary.empty:
        return "No data available."
    row = summary.loc[
        summary[value_column].idxmax()
    ]
    return (
        f"{row[category_column]} has the highest "
        f"recorded sales of "
        f"{row[value_column]:,.2f} million."
    )
def percentage_share(value, total):
    if total == 0:
        return 0
    return (value / total) * 100
def trend_message(yearly_data):
    if yearly_data.empty:
        return "No yearly data available."
    first = yearly_data.iloc[0]
    last = yearly_data.iloc[-1]
    return (
        f"Sales changed from "
        f"{first['Global_Sales']:.2f} million "
        f"in {int(first['Year'])} to "
        f"{last['Global_Sales']:.2f} million "
        f"in {int(last['Year'])}."
    )