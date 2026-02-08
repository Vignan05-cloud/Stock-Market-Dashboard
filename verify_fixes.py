
import yfinance as yf
import pandas as pd

def test_fixes():
    # Simulate what app.py does
    ticker = "RDDT" # Recent IPO
    start = "2023-01-01"
    end = pd.Timestamp.now().strftime('%Y-%m-%d')
    
    print(f"Testing {ticker} with start date {start}...")
    try:
        data = yf.download(ticker, start=start, end=end, progress=False)
        
        # 1. Test Flattening
        print(f"Original columns type: {type(data.columns)}")
        if isinstance(data.columns, pd.MultiIndex):
            print("Detected MultiIndex. Flattening...")
            data.columns = data.columns.droplevel(1)
            print("Columns flattened.")
        
        if 'Close' in data.columns:
            print("SUCCESS: 'Close' column found after flattening.")
        else:
            print("FAILURE: 'Close' column NOT found.")
            
        # 2. Test Dynamic Date Warning
        actual_start = data.index.min().date()
        requested_start = pd.to_datetime(start).date()
        
        print(f"Requested Start: {requested_start}")
        print(f"Actual Start: {actual_start}")
        
        if actual_start > requested_start:
            print(f"SUCCESS: Logic detection worked. Actual start {actual_start} > Requested {requested_start}.")
        else:
            print("Logic check: Dates match or actual is older (unexpected for RDDT vs 2023).")

    except Exception as e:
        print(f"Error during test: {e}")

if __name__ == "__main__":
    test_fixes()
