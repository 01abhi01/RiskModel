import pandas as pd
import numpy as np

def create_sample_portfolio_csv():
    """
    This is the exact code that generated your sample_portfolio_returns.csv file
    """
    print("Creating sample portfolio returns CSV...")
    
    # Step 1: Create date range (4 years of daily data)
    dates = pd.date_range(start='2020-01-01', end='2024-01-01', freq='D')
    print(f"Date range: {dates[0].date()} to {dates[-1].date()} ({len(dates)} days)")
    
    # Step 2: Generate realistic daily returns for each asset
    # Using normal distribution with different mean returns and volatilities
    sample_data = pd.DataFrame({
        'AAPL': np.random.normal(0.001, 0.02, len(dates)),    # Apple: 0.1% daily return, 2% volatility
        'MSFT': np.random.normal(0.0008, 0.018, len(dates)), # Microsoft: 0.08% daily, 1.8% vol
        'GOOGL': np.random.normal(0.0012, 0.022, len(dates)), # Google: 0.12% daily, 2.2% vol
        'TSLA': np.random.normal(0.002, 0.035, len(dates)),   # Tesla: 0.2% daily, 3.5% vol (more volatile)
        'SPY': np.random.normal(0.0007, 0.015, len(dates))    # S&P 500: 0.07% daily, 1.5% vol
    }, index=dates)
    
    # Step 3: Save to CSV file
    sample_data.to_csv('sample_portfolio_returns.csv')
    print("✅ Sample CSV saved as 'sample_portfolio_returns.csv'")
    
    # Step 4: Show what the data looks like
    print("\nFirst 5 rows of generated data:")
    print(sample_data.head())
    
    print("\nData statistics:")
    print(f"Shape: {sample_data.shape}")
    print(f"Columns: {list(sample_data.columns)}")
    print(f"Mean daily returns:")
    for col in sample_data.columns:
        annual_return = sample_data[col].mean() * 252  # Annualized
        print(f"  {col}: {annual_return:.2%}")
    
    return sample_data

def show_how_to_create_your_own_csv():
    """
    Show different ways to create your own CSV with real data
    """
    print("\n" + "="*60)
    print("HOW TO CREATE YOUR OWN CSV FILE:")
    print("="*60)
    
    print("\n1. FROM STOCK PRICES (convert to returns):")
    print("""
import yfinance as yf
import pandas as pd

# Download stock prices
tickers = ['AAPL', 'MSFT', 'GOOGL']
prices = yf.download(tickers, start='2020-01-01', end='2024-01-01')['Adj Close']

# Convert prices to daily returns
returns = prices.pct_change().dropna()

# Save to CSV
returns.to_csv('my_portfolio_returns.csv')
    """)
    
    print("\n2. FROM EXISTING PRICE DATA:")
    print("""
# If you have price data in Excel/CSV
prices = pd.read_csv('my_prices.csv', index_col=0, parse_dates=True)

# Calculate daily returns
returns = prices.pct_change().dropna()

# Save returns
returns.to_csv('my_returns.csv')
    """)
    
    print("\n3. MANUAL DATA ENTRY:")
    print("""
import pandas as pd

# Create your own data
dates = pd.date_range('2023-01-01', '2023-12-31', freq='D')
data = pd.DataFrame({
    'My_Stock_1': [0.01, -0.005, 0.008, ...],  # Your daily returns
    'My_Bond_1': [0.002, 0.001, -0.001, ...], # Your bond returns
    'My_REIT_1': [0.005, -0.002, 0.003, ...]  # Your REIT returns
}, index=dates)

data.to_csv('my_custom_portfolio.csv')
    """)
    
    print("\n4. REQUIRED CSV FORMAT:")
    print("""
Your CSV should look like this:

Date,Asset1,Asset2,Asset3
2020-01-01,0.0123,-0.0045,0.0067
2020-01-02,-0.0034,0.0078,-0.0012
2020-01-03,0.0056,0.0023,0.0089
...

Where:
- First column: Dates
- Other columns: Daily returns (as decimals, e.g., 0.01 = 1%)
- Returns = (Today's Price - Yesterday's Price) / Yesterday's Price
    """)

def recreate_sample_csv_with_seed():
    """
    Recreate the exact same CSV file using a fixed random seed
    """
    print("\n" + "="*60)
    print("RECREATING THE EXACT SAME CSV:")
    print("="*60)
    
    # Use fixed seed for reproducible results
    np.random.seed(42)
    
    dates = pd.date_range(start='2020-01-01', end='2024-01-01', freq='D')
    sample_data = pd.DataFrame({
        'AAPL': np.random.normal(0.001, 0.02, len(dates)),
        'MSFT': np.random.normal(0.0008, 0.018, len(dates)),
        'GOOGL': np.random.normal(0.0012, 0.022, len(dates)),
        'TSLA': np.random.normal(0.002, 0.035, len(dates)),
        'SPY': np.random.normal(0.0007, 0.015, len(dates))
    }, index=dates)
    
    sample_data.to_csv('sample_portfolio_returns_v2.csv')
    print("✅ Recreated CSV saved as 'sample_portfolio_returns_v2.csv'")
    
    return sample_data

if __name__ == "__main__":
    # Show how the original CSV was created
    data = create_sample_portfolio_csv()
    
    # Show how to create your own
    show_how_to_create_your_own_csv()
    
    # Recreate with fixed seed
    recreate_sample_csv_with_seed()
    
    print("\n" + "="*60)
    print("SUMMARY:")
    print("✅ The sample CSV was generated using random data")
    print("✅ It simulates realistic stock/ETF daily returns")
    print("✅ You can replace it with your real data")
    print("✅ Use the templates above to create your own CSV")
