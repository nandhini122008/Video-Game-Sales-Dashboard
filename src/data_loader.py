from pathlib import Path
import pandas as pd
import streamlit as st
PROJECT_ROOT = Path(__file__).resolve().parents[1] #indentifies the main folder which is Video_Game_sales_dashboard
RAW_DATA_PATH = (
    PROJECT_ROOT / "data" / "raw" / "vgsales.csv"
)
PROCESSED_DATA_PATH = (
    PROJECT_ROOT / "data" / "processed" / "cleaned_vgsales.csv"
)
REQUIRED_COLUMNS = [
    "Rank",
    "Name",
    "Platform",
    "Year",
    "Genre",
    "Publisher",
    "NA_Sales",
    "EU_Sales",
    "JP_Sales",
    "Other_Sales",
    "Global_Sales"
]
def load_raw_data(path=RAW_DATA_PATH):#whenever we call load_raw_data it uses the RAW_DATA_PATH as default ,we can also specify the path
    path = Path(path)#convert given path into path object
    if not path.exists():
        raise FileNotFoundError(
            f"Dataset not found: {path}"
        )
    df = pd.read_csv(path)
    missing_columns = [
        col for col in REQUIRED_COLUMNS
        if col not in df.columns
    ]
    if missing_columns:
        raise ValueError(
            f"Missing columns: {missing_columns}"
        )
    return df
@st.cache_data
def load_clean_data():
    from src.preprocessing import clean_data
    raw_df = load_raw_data()
    return clean_data(raw_df)
def save_processed_data(df):
    PROCESSED_DATA_PATH.parent.mkdir(
        parents=True,
        exist_ok=True
    )
    df.to_csv(
        PROCESSED_DATA_PATH,
        index=False
    )
    return PROCESSED_DATA_PATH