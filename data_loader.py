import pandas as pd

def load_data(file_path):
    """
    Load historical stock data from CSV.
    CSV must have 'Date' and 'Close' columns.
    """
    df = pd.read_csv(file_path, parse_dates=['Date'])
    df.sort_values('Date', inplace=True)
    df.reset_index(drop=True, inplace=True)
    return df