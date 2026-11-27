from src.metrics import yearly_sales
def get_yearly_analysis(df):
    result = yearly_sales(df)
    return result