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

![Bar chart of risk for each company](risk_chart.png)

Palantir (PLTR) was the riskiest, with the biggest swings and having a risk of 4.24%. JPMorgan (JPM) came 4th, and Walmart (WMT) took the crown for the safest. With Apple (AAPL) and Tesla (TSLA) staying in the midtable.

## Was I right?

Partly. I got two right:

- **Palantir (PLTR):** I predicted it would be the riskiest, and it was. I guessed this from the fact that if I walked in New York and asked someone in 2021 "What is Palantir?" they wouldn't know
- **JPMorgan (JPM):** I put it in 4th, which is where it finished. I expected that from one of the biggest banks in the world.

The one that shocked me the most was one that I rarely even check: Walmart (WMT). I ranked it 2nd riskiest because I thought it would have a really bad outcome here, but it was the safest of all 5.

## How to run it

```bash
python -m pip install yfinance pandas matplotlib
python main.py
```
