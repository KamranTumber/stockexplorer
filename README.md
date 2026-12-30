# Stock Explorer

**Which of these 5 companies was the riskiest to own over the last 5 years?**

| Company | Ticker | Type of business |
| --- | --- | --- |
| Apple | AAPL | Tech |
| Walmart | WMT | Supermarket |
| JPMorgan | JPM | Bank |
| Palantir | PLTR | Software |
| Tesla | TSLA | Cars |

## My prediction

I wrote this before downloading any data.

| Rank | Company | Ticker | Type of business | Why |
| --- | --- | --- | --- | --- |
| 1 (riskiest) | Palantir | PLTR | Software | Because Palantir was new at the time and not many people knew about it |
| 2 | Walmart | WMT | Supermarket | It's a supermarket where a family feud can turn into a crash |
| 3 | Tesla | TSLA | Cars | Strong in 2026, but was on the rise in 2021 with a LOT of haters |
| 4 | JPMorgan | JPM | Bank | Strong earnings and returns every year but have had their bad times |
| 5 (safest) | Apple | AAPL | Tech | One of the most valuable companies in the market. Consistent and innovative, what could have gone wrong after that futuristic product lineup |
## How I measure risk

1. Download 5 years of daily closing prices with `yfinance`.
2. Work out each daily return, which is the % change from one day to the next.
3. Find the standard deviation of the daily returns. A bigger number means bigger swings, so more risk.

## Results

_Not done yet._

## Was I right?

_Not done yet._

## How to run it

```bash
python -m pip install yfinance pandas matplotlib
python main.py
```