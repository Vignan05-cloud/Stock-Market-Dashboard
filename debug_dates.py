
import yfinance as yf
import pandas as pd

def test_dates():
    # RDDT listed in March 2024. Requesting from 2023.
    ticker = "RDDT"
    start = "2023-01-01"
    end = pd.Timestamp.now().strftime('%Y-%m-%d')
    
    print(f"Downloading {ticker} from {start} to {end}...")
    try:
        data = yf.download(ticker, start=start, end=end, progress=False)
        print("Data shape:", data.shape)
        print("Columns:", data.columns)
        if not data.empty:
            print("First index:", data.index[0])
            print("Head:\n", data.head())
            if 'Close' in data.columns:
                print("'Close' column found.")
            else:
                print("'Close' column NOT found. Available levels:", data.columns.levels if hasattr(data.columns, 'levels') else data.columns)
        else:
            print("Data is empty.")
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    test_dates()
