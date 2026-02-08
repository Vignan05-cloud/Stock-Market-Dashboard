import streamlit as st
import yfinance as yf
import pandas as pd
import plotly.graph_objs as go
import requests

# App title and configuration
st.set_page_config(page_title="Stock Market Dashboard", layout="wide")
st.title("📈 Stock Market Dashboard")

# Fetch data
def search_symbol(query):
    url = "https://query2.finance.yahoo.com/v1/finance/search"
    params = {"q": query, "quotesCount": 1, "newsCount": 0}
    headers = {'User-Agent': 'Mozilla/5.0'}
    try:
        response = requests.get(url, params=params, headers=headers)
        data = response.json()
        if 'quotes' in data and len(data['quotes']) > 0:
            return data['quotes'][0]
        return None
    except Exception:
        return None

# Sidebar for user input
st.sidebar.header("User Input")
user_input = st.sidebar.text_input("Enter Company Name or Ticker", "Apple")

# Search logic
search_result = search_symbol(user_input)
if search_result:
    ticker = search_result['symbol']
    st.sidebar.success(f"Found: {search_result.get('shortname', ticker)} ({ticker})")
else:
    ticker = user_input.upper()
    if user_input:
        st.sidebar.warning("No match found, trying as specific ticker.")

start_date = st.sidebar.date_input("Start Date", pd.to_datetime("2023-01-01"))
end_date = st.sidebar.date_input("End Date", pd.to_datetime("today"))

# Fetch data
def load_data(ticker, start, end):
    try:
        data = yf.download(ticker, start=start, end=end)
        if data.empty:
            st.error("No data found for this ticker. Please check the symbol.")
            return None
        
        # Flatten MultiIndex columns if present
        if isinstance(data.columns, pd.MultiIndex):
            data.columns = data.columns.droplevel(1)
            
        return data
    except Exception as e:
        st.error(f"Error fetching data: {e}")
        return None

data = load_data(ticker, start_date, end_date)

if data is not None and not data.empty:
    # Check for dynamic date adjustment
    actual_start_date = data.index.min().date()
    if actual_start_date > start_date:
        st.warning(f"Note: Data for {ticker} is only available starting from {actual_start_date}. The graph will display from this date.")
        
    # Display raw data
    st.subheader(f"Raw Data for {ticker}")
    st.write(data.tail())

    # Plotting
    st.subheader("Price History")
    
    # Check if 'Close' column exists (yfinance structure can vary)
    if 'Close' in data.columns:
         # Create interactive plot
        fig = go.Figure()
        fig.add_trace(go.Scatter(x=data.index, y=data['Close'], mode='lines', name='Close Price'))
        
        # Simple Moving Average (SMA)
        if st.sidebar.checkbox("Show 50-Day SMA"):
            data['SMA50'] = data['Close'].rolling(window=50).mean()
            fig.add_trace(go.Scatter(x=data.index, y=data['SMA50'], mode='lines', name='SMA 50'))

        fig.update_layout(title=f"{ticker} Stock Price", xaxis_title="Date", yaxis_title="Price")
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.warning("Could not find 'Close' price column in returned data.")

else:
    st.info("Please enter a valid ticker to view data.")
