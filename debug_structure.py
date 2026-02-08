
import yfinance as yf
import pandas as pd

def debug_meesho():
    ticker = "MEESHO.NS"
    print(f"Downloading {ticker}...")
    try:
        data = yf.download(ticker, start="2023-01-01", progress=False)
        print("Columns Type:", type(data.columns))
        print("Columns:", data.columns)
        if isinstance(data.columns, pd.MultiIndex):
            print("MultiIndex Levels:", data.columns.levels)
        
        print("\nHead:")
        print(data.head())
        
        if 'Close' in data.columns:
            print("\n'Close' is in columns.")
            print("data['Close'] type:", type(data['Close']))
            print(data['Close'].head())
        else:
            print("\n'Close' NOT in columns.")
            
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    debug_meesho()
