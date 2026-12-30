import yfinance as yf

# My 5 tickers of choice for this project are Apple, Walmart, JPMorgan Chase, Palantir, and Tesla. I chose these companies because they are well-known and have a significant impact on the stock market. Additionally, they represent different sectors of the economy, which allows for a more diverse analysis of stock performance over time.
tickers = ["AAPL", "WMT", "JPM", "PLTR", "TSLA"]
data = yf.download(tickers, period="5y")

# The data variable now contains the historical stock prices for the selected tickers over the past 5 years. The 'Close' column represents the closing prices of each stock on each trading day. By extracting this column, we can analyze the performance of these stocks over time.
prices = data['Close']
prices.to_csv('stock_prices.csv')  # Save the closing prices to a CSV file for further analysis

# Added print statements to check the shape of the prices DataFrame, display the first few rows, and check for any missing values in the dataset.
print(prices.shape)
print(prices.head())
print(prices.isna().sum())

# added a line to calculate the daily returns of the stocks using the pct_change() method, which computes the percentage change between the current and previous elements in the DataFrame. This will help us understand how the stock prices have changed on a daily basis.
returns = prices.pct_change()*100  # Calculate daily returns 
print(returns.head())

risk = returns.std().sort_values(ascending=False)  # Calculate the standard deviation of daily returns to assess risk 
print(risk)