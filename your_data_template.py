# SIMPLE TEMPLATE FOR YOUR OWN DATA
# Replace the sample data below with your actual data

import pandas as pd
import numpy as np
from finance_risk_model import FinanceRiskModel

def load_your_data():
    """
    REPLACE THIS SECTION WITH YOUR ACTUAL DATA
    
    Option 1: Load from CSV file
    """
    # Uncomment and modify this line to load your CSV:
    # your_data = pd.read_csv('your_file.csv', index_col=0, parse_dates=True)
    
    # For now, using sample data - REPLACE THIS:
    dates = pd.date_range('2020-01-01', '2024-01-01', freq='D')
    your_data = pd.DataFrame({
        'Stock_1': np.random.normal(0.001, 0.02, len(dates)),
        'Stock_2': np.random.normal(0.0008, 0.015, len(dates)),
        'Bond_1': np.random.normal(0.0003, 0.005, len(dates)),
        'REIT_1': np.random.normal(0.0007, 0.018, len(dates)),
    }, index=dates)
    
    return your_data

def set_your_portfolio_weights():
    """
    DEFINE YOUR PORTFOLIO WEIGHTS HERE
    Must sum to 1.0
    """
    weights = {
        'Stock_1': 0.4,    # 40%
        'Stock_2': 0.3,    # 30%
        'Bond_1': 0.2,     # 20%
        'REIT_1': 0.1,     # 10%
    }
    return weights

def set_your_credit_ratings():
    """
    DEFINE CREDIT RATINGS FOR YOUR ASSETS
    """
    ratings = {
        'Stock_1': 'A',      # Your rating for Stock_1
        'Stock_2': 'BBB',    # Your rating for Stock_2
        'Bond_1': 'AAA',     # Your rating for Bond_1
        'REIT_1': 'BB',      # Your rating for REIT_1
    }
    return ratings

def run_analysis_with_your_data():
    """
    Run the complete risk analysis with your data
    """
    print("Loading your portfolio data...")
    
    # Load your data
    returns_data = load_your_data()
    portfolio_weights = set_your_portfolio_weights()
    
    # Convert weights to array in correct order
    weights_array = [portfolio_weights[col] for col in returns_data.columns]
    
    # Initialize risk model
    risk_model = FinanceRiskModel()
    risk_model.load_portfolio_data(returns_data, weights_array)
    
    # Generate full risk report
    risk_model.generate_risk_report()
    
    # Additional analysis with your credit ratings
    credit_ratings = set_your_credit_ratings()
    credit_analysis = risk_model.credit_risk_model(credit_ratings)
    
    print("\n=== YOUR CREDIT RISK ANALYSIS ===")
    for asset, risk in credit_analysis.items():
        print(f"{asset}: Default Risk = {risk['probability_default']:.2%}, Expected Loss = {risk['expected_loss']:.2%}")
    
    return risk_model

if __name__ == "__main__":
    print("=== ANALYZING YOUR PORTFOLIO ===")
    model = run_analysis_with_your_data()
    
    print("\n=== TO USE YOUR REAL DATA ===")
    print("1. Edit the load_your_data() function")
    print("2. Update your portfolio weights in set_your_portfolio_weights()")
    print("3. Set credit ratings in set_your_credit_ratings()")
    print("4. Run this script again!")
