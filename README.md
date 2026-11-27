
# Video Game Global Sales Dashboard

## Project Overview

An interactive Streamlit dashboard for analyzing
historical video game global sales.

## Dataset Location

Place the dataset at:

data/raw/vgsales.csv

## Installation

Create a virtual environment:

python -m venv .venv

Activate it on Windows:

.venv\Scripts\activate

Install the requirements:

pip install -r requirements.txt

## Run Dashboard

streamlit run app.py

## Run Tests

pytest -q

## Technologies

- Python
- Streamlit
- Pandas
- NumPy
- Plotly
- SciPy
- Statsmodels

## Dataset Notes

Sales are expressed in millions of units.

Missing years are not fabricated.

Missing publishers are categorized as Unknown.

The original dataset is not modified.