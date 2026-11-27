import streamlit as st
from src.data_loader import load_raw_data
from src.preprocessing import clean_data
@st.cache_data(show_spinner="Loading dataset...")
def load_dashboard_data():
    raw_df = load_raw_data()
    cleaned_df = clean_data(raw_df)
    return cleaned_df
def render_global_filters(df):
    st.sidebar.header("Dashboard Filters")
    filtered_df = df.copy()
    # Year filter
    valid_years = (
        df["Year"]
        .dropna()
        .astype(int)
        .unique()
        .tolist()
    )
    valid_years = sorted(valid_years)
    if valid_years:
        selected_years = st.sidebar.slider(
            "Select Year Range",
            min_value=min(valid_years),
            max_value=max(valid_years),
            value=(
                min(valid_years),
                max(valid_years)
            )
        )
        filtered_df = filtered_df[
            filtered_df["Year"].between(
                selected_years[0],
                selected_years[1]
            )
            | filtered_df["Year"].isna()
        ]
    # Platform filter
    platforms = sorted(
        df["Platform"].dropna().unique()
    )
    selected_platforms = st.sidebar.multiselect(
        "Select Platforms",
        platforms
    )
    if selected_platforms:

        filtered_df = filtered_df[
            filtered_df["Platform"].isin(
                selected_platforms
            )
        ]
    # Genre filter
    genres = sorted(
        df["Genre"].dropna().unique()
    )
    selected_genres = st.sidebar.multiselect(
        "Select Genres",
        genres
    )
    if selected_genres:
        filtered_df = filtered_df[
            filtered_df["Genre"].isin(
                selected_genres
            )
        ]
    # Publisher filter
    publishers = sorted(
        df["Publisher"].dropna().unique()
    )
    selected_publishers = st.sidebar.multiselect(
        "Select Publishers",
        publishers
    )
    if selected_publishers:
        filtered_df = filtered_df[
            filtered_df["Publisher"].isin(
                selected_publishers
            )
        ]
    # Game title search
    search = st.sidebar.text_input(
        "Search Game Name"
    )
    if search:
        filtered_df = filtered_df[
            filtered_df["Name"].str.contains(
                search,
                case=False,
                na=False
            )
        ]
    st.sidebar.write(
        f"Games selected: {len(filtered_df):,}"
    )
    return filtered_df
def show_table_and_download(
    df,
    filename,
    label="Download CSV"
):
    st.dataframe(
        df,
        use_container_width=True,
        hide_index=True
    )
    st.download_button(
        label=label,
        data=df.to_csv(index=False).encode("utf-8"),
        file_name=filename,
        mime="text/csv"
    )
def show_empty_message(df):
    if df.empty:
        st.warning(
            "No records match the selected filters. "
            "Please change the filters."
        )
        return True
    return False