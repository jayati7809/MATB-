import numpy as np  
import pandas as pd

def moving_average_crossover(df, short_window=5, long_window=20):
    """
    Simple Moving Average Crossover Strategy
    Buy when short MA crosses above long MA, sell when below.
    """
    df['Short_MA'] = df['Close'].rolling(window=short_window).mean()
    df['Long_MA'] = df['Close'].rolling(window=long_window).mean()
    df['Signal'] = 0

    # Correct assignment to avoid SettingWithCopyWarning
    df.loc[short_window:, 'Signal'] = np.where(
        df.loc[short_window:, 'Short_MA'] > df.loc[short_window:, 'Long_MA'],
        1,
        -1
    )

    return df

