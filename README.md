# Moving Average Trading Backtest

A small Python project that tests a moving average strategy on two years of Apple (AAPL) daily closing prices and compares it with buy and hold.

## How the strategy works

Each day, the program looks only at earlier prices and computes:

- a **short average** of the last 5 days
- a **long average** of the last 30 days

It starts with $1000 of simulated money and holds at most one share:

- **Buy** if the short average is above the long average and it has no share
- **Sell** if the short average is below the long average and it has a share

A share still held at the end is counted at the last price.

## Files

- `get_prices.py` downloads the prices into `prices.txt`
- `price_bot.py` runs the backtest

## How to run

```
pip install yfinance
python get_prices.py
python price_bot.py
```

## Results

Run on 23 December 2026, starting with $1000:

| Strategy | Money at the end |
|---|---|
| Moving average | $1021.32 |
| Buy and hold | $1116.19 |

The strategy made money but did worse than buy and hold. Results change with the download date.

## Limitations

- No trading fees or taxes
- Only one stock and one time period
- The window sizes were not chosen by systematic testing

This is a learning project, not financial advice.
