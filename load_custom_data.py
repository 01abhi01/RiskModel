import pandas as pd
import numpy as np
from finance_risk_model import FinanceRiskModel
import yfinance as yf  # For downloading real market data
from datetime import datetime, timedelta

# Method 1: Load data from CSV files
def load_data_from_csv():
    """
    Load your own portfolio data from CSV files
    Expected CSV format:
    - Date column (index)
    - Asset columns with daily returns
    """
    try:
        # Example: Load from CSV file
        # Your CSV should have columns: Date, AAPL, MSFT, GOOGL, etc.
        # data = pd.read_csv('your_portfolio_returns.csv', index_col='Date', parse_dates=True)
        
        # For demonstration, create sample CSV format
        dates = pd.date_range(start='2020-01-01', end='2024-01-01', freq='D')
        sample_data = pd.DataFrame({
            'AAPL': np.random.normal(0.001, 0.02, len(dates)),
            'MSFT': np.random.normal(0.0008, 0.018, len(dates)),
            'GOOGL': np.random.normal(0.0012, 0.022, len(dates)),
            'TSLA': np.random.normal(0.002, 0.035, len(dates)),
            'SPY': np.random.normal(0.0007, 0.015, len(dates))
        }, index=dates)
        
        # Save sample data to show format
        sample_data.to_csv('sample_portfolio_returns.csv')
        print("Sample CSV created: sample_portfolio_returns.csv")
        
        return sample_data
        
    except Exception as e:
        print(f"Error loading CSV: {e}")
        return None

# Method 2: Download real market data
def download_real_market_data(tickers, start_date='2020-01-01', end_date='2024-01-01'):
    """
    Download real market data using yfinance
    tickers: list of stock symbols ['AAPL', 'MSFT', 'GOOGL']
    """
    try:
        print(f"Downloading data for: {tickers}")
        
        # Download price data
        data = yf.download(tickers, start=start_date, end=end_date, progress=False)
        
        # Calculate daily returns
        if len(tickers) == 1:
            prices = data['Adj Close']
            returns = prices.pct_change().dropna()
            returns = pd.DataFrame({tickers[0]: returns})
        else:
            prices = data['Adj Close']
            returns = prices.pct_change().dropna()
        
        print(f"Downloaded {len(returns)} days of data")
        return returns
        
    except Exception as e:
        print(f"Error downloading data: {e}")
        return None

# Method 3: Load data from Excel
def load_data_from_excel(file_path, sheet_name='Sheet1'):
    """
    Load portfolio data from Excel file
    """
    try:
        data = pd.read_excel(file_path, sheet_name=sheet_name, index_col=0, parse_dates=True)
        print(f"Loaded Excel data: {data.shape}")
        return data
    except Exception as e:
        print(f"Error loading Excel: {e}")
        return None

# Method 4: Create data from price data
def convert_prices_to_returns(price_data):
    """
    Convert price data to returns data for the risk model
    """
    returns = price_data.pct_change().dropna()
    return returns

# Method 5: Custom portfolio weights
def create_custom_portfolio():
    """
    Example of creating a custom portfolio with specific weights
    """
    # Your real data - replace with actual data loading
    tickers = ['AAPL', 'MSFT', 'GOOGL', 'TSLA', 'BND']  # Mix of stocks and bonds
    returns_data = download_real_market_data(tickers)
    
    if returns_data is None:
        # Fallback to sample data if download fails
        returns_data = load_data_from_csv()
    
    # Define custom portfolio weights (must sum to 1.0)
    custom_weights = {
        'AAPL': 0.25,    # 25% Apple
        'MSFT': 0.20,    # 20% Microsoft  
        'GOOGL': 0.15,   # 15% Google
        'TSLA': 0.10,    # 10% Tesla
        'BND': 0.30      # 30% Bonds (or SPY if BND not available)
    }
    
    # Convert to array matching the order of columns
    weights_array = [custom_weights.get(col, 0) for col in returns_data.columns]
    
    return returns_data, weights_array

# Method 6: Credit ratings for your assets
def define_credit_ratings():
    """
    Define credit ratings for your specific assets
    """
    credit_ratings = {
        'AAPL': 'AA',
        'MSFT': 'AAA', 
        'GOOGL': 'AA',
        'TSLA': 'BB',    # More speculative
        'BND': 'AAA'     # Bond fund
    }
    
    # Custom recovery rates (optional)
    recovery_rates = {
        'AAPL': 0.6,     # 60% recovery expected
        'MSFT': 0.65,    # 65% recovery expected
        'GOOGL': 0.6,
        'TSLA': 0.3,     # Lower recovery for speculative stock
        'BND': 0.8       # Higher recovery for bonds
    }
    
    return credit_ratings, recovery_rates

# Method 7: Trading volumes for liquidity analysis
def define_trading_volumes():
    """
    Define average daily trading volumes for liquidity analysis
    """
    trading_volumes = {
        'AAPL': 75000000,    # $75M average daily volume
        'MSFT': 45000000,    # $45M average daily volume
        'GOOGL': 35000000,   # $35M average daily volume
        'TSLA': 25000000,    # $25M average daily volume
        'BND': 15000000      # $15M average daily volume
    }
    
    return trading_volumes

# Complete example using your own data
def run_custom_risk_analysis():
    """
    Complete example of running risk analysis with your own data
    """
    print("=== LOADING YOUR CUSTOM DATA ===")
    
    # Step 1: Load your data
    returns_data, weights = create_custom_portfolio()
    
    if returns_data is None:
        print("Failed to load data")
        return
    
    # Step 2: Initialize risk model with your data
    risk_model = FinanceRiskModel()
    risk_model.load_portfolio_data(returns_data, weights)
    
    # Step 3: Run basic risk analysis
    print("\n=== BASIC RISK ANALYSIS ===")
    basic_metrics = risk_model.calculate_basic_metrics()
    for metric, value in basic_metrics.items():
        print(f"{metric}: {value:.4f}")
    
    # Step 4: Value at Risk analysis
    print("\n=== VALUE AT RISK ===")
    var_results = risk_model.calculate_var_cvar(method='historical')
    for metric, value in var_results.items():
        print(f"{metric}: {value:.4f}")
    
    # Step 5: Credit risk analysis with your ratings
    print("\n=== CREDIT RISK ANALYSIS ===")
    credit_ratings, recovery_rates = define_credit_ratings()
    credit_risk = risk_model.credit_risk_model(credit_ratings, recovery_rates)
    
    for asset, risk_data in credit_risk.items():
        print(f"{asset}:")
        print(f"  Default Probability: {risk_data['probability_default']:.4f}")
        print(f"  Expected Loss: {risk_data['expected_loss']:.4f}")
    
    # Step 6: Liquidity risk analysis
    print("\n=== LIQUIDITY RISK ===")
    trading_volumes = define_trading_volumes()
    liquidity_risk = risk_model.liquidity_risk_assessment(trading_volumes)
    
    for asset, liquidity_data in liquidity_risk.items():
        print(f"{asset}: Liquidation Days = {liquidity_data['estimated_liquidation_days']:.1f}")
    
    # Step 7: Custom stress testing
    print("\n=== STRESS TESTING ===")
    custom_stress_scenarios = {
        'Tech_Crash': {'AAPL': -0.15, 'MSFT': -0.12, 'GOOGL': -0.18, 'TSLA': -0.25},
        'Interest_Rate_Rise': {'BND': -0.08, 'AAPL': -0.05, 'MSFT': -0.04},
        'Market_Volatility': {'TSLA': -0.30, 'AAPL': -0.10, 'GOOGL': -0.12}
    }
    
    stress_results = risk_model.stress_testing(custom_stress_scenarios)
    for scenario, result in stress_results.items():
        print(f"{scenario}: Portfolio Impact = {result['portfolio_return']:.4f}")
    
    return risk_model

# Data format examples
def create_data_format_examples():
    """
    Show the expected data formats for different input methods
    """
    print("=== DATA FORMAT EXAMPLES ===\n")
    
    print("1. CSV Format (save as 'your_data.csv'):")
    print("Date,AAPL,MSFT,GOOGL,TSLA")
    print("2020-01-01,0.0123,-0.0045,0.0067,0.0234")
    print("2020-01-02,-0.0034,0.0078,-0.0012,0.0156")
    print("...")
    
    print("\n2. Excel Format:")
    print("Sheet with Date column as index, asset returns as columns")
    
    print("\n3. Direct DataFrame:")
    print("pandas DataFrame with DatetimeIndex and asset columns")
    
    print("\n4. Portfolio Weights (must sum to 1.0):")
    print("{'AAPL': 0.3, 'MSFT': 0.25, 'GOOGL': 0.2, 'TSLA': 0.25}")

if __name__ == "__main__":
    # Show data format examples
    create_data_format_examples()
    
    print("\n" + "="*60)
    
    # Run complete custom analysis
    model = run_custom_risk_analysis()
    
    print("\n=== READY FOR YOUR DATA ===")
    print("To use your own data:")
    print("1. Replace the sample data with your CSV/Excel file")
    print("2. Update asset names and weights")
    print("3. Modify credit ratings and volumes")
    print("4. Run the analysis!")
