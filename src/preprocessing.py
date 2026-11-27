import pandas as pd
SALES_COLUMNS = [
    "NA_Sales",
    "EU_Sales",
    "JP_Sales",
    "Other_Sales",
    "Global_Sales"
]
def clean_data(df):
    clean_df = df.copy()
    # Convert numerical columns
    numerical_columns = [
        "Rank",
        "Year"
    ] + SALES_COLUMNS
    for column in numerical_columns:
        clean_df[column] = pd.to_numeric(
            clean_df[column],
            errors="coerce"#converts invalid numerical values into NaN instead of generating error
        )
    # Clean text columns
    text_columns = [
        "Name",
        "Platform",
        "Genre",
        "Publisher"
    ]
    for column in text_columns:
        clean_df[column] = (
            clean_df[column]
            .astype("string")
            .str.strip()#removes unnecessary spaces
        )
    # Handle missing publishers
    clean_df["Publisher"] = (
        clean_df["Publisher"]
        .fillna("Unknown")
        .replace("", "Unknown")
    )
    # Handle missing game names and categories
    clean_df["Name"] = clean_df["Name"].fillna(
        "Unknown title"
    )
    clean_df["Genre"] = clean_df["Genre"].fillna(
        "Unknown"
    )
    clean_df["Platform"] = clean_df["Platform"].fillna(
        "Unknown"
    )
    # Remove exact duplicate rows only
    clean_df = clean_df.drop_duplicates()
    clean_df.reset_index(
        drop=True,#removes old index
        inplace=True#modifies the dataframe directly
    )
    return clean_df
def data_quality_report(df):
    report = pd.DataFrame({
        "Column": df.columns,
        "Data Type": [
            str(df[col].dtype)
            for col in df.columns
        ],
        "Missing Values": [
            df[col].isnull().sum()
            for col in df.columns
        ],
        "Unique Values": [
            df[col].nunique()
            for col in df.columns
        ]
    })
    return report
def validate_sales(df):
    return {
        "Negative Sales": int(
            (df[SALES_COLUMNS] < 0).sum().sum()
        ),
        "Missing Sales": int(
            df[SALES_COLUMNS].isnull().sum().sum()
        ),
        "Duplicate Rows": int(
            df.duplicated().sum()
        )
    }