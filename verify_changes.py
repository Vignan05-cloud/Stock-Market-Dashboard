
import requests
import sys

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
    except Exception as e:
        print(f"Error: {e}")
        return None

def test_search():
    test_cases = ["Apple", "Tesla", "MSFT", "NonExistentCompanyXYZ"]
    for query in test_cases:
        result = search_symbol(query)
        print(f"Query: {query}, Result: {result['symbol'] if result else 'None'}")

if __name__ == "__main__":
    test_search()
