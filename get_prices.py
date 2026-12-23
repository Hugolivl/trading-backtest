import yfinance as yf

data = yf.Ticker("AAPL").history(period="2y")

with open("prices.txt", "w") as file:
    for price in data["Close"].dropna():
        file.write(str(price) + "\n")