from data_loader import load_data
from strategies import moving_average_crossover
from profit_maximization import max_profit

def main():
    # 1. Load data
    file_path = 'data/AAPL.csv'  # Replace with your CSV path
    df = load_data(file_path)
    
    # 2. Apply strategy
    df = moving_average_crossover(df)
    print(df[['Date', 'Close', 'Short_MA', 'Long_MA', 'Signal']].tail(10))
    
    # 3. Max profit calculation
    prices = df['Close'].tolist()
    profit = max_profit(prices)
    print(f"\nMaximum achievable profit (unlimited transactions): ${profit:.2f}")

if __name__ == "__main__":
    main()
