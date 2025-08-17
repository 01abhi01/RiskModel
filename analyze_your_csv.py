# USING YOUR EXISTING CSV DATA
# This shows how to load and analyze your actual CSV file

import pandas as pd
import numpy as np
from finance_risk_model import FinanceRiskModel

def load_your_csv_data():
    """
    Load your existing sample_portfolio_returns.csv file
    """
    try:
        # Load your CSV file
        data = pd.read_csv('sample_portfolio_returns.csv', index_col=0, parse_dates=True)
        print(f"✅ Loaded CSV data: {data.shape[0]} days, {data.shape[1]} assets")
        print(f"Assets: {list(data.columns)}")
        print(f"Date range: {data.index[0].date()} to {data.index[-1].date()}")
        return data
    
    except FileNotFoundError:
        print("❌ CSV file not found. Make sure 'sample_portfolio_returns.csv' exists.")
        return None
    except Exception as e:
        print(f"❌ Error loading CSV: {e}")
        return None

def analyze_your_csv_portfolio():
    """
    Complete analysis using your CSV data
    """
    print("=== ANALYZING YOUR CSV DATA ===\n")
    
    # Load your data
    returns_data = load_your_csv_data()
    if returns_data is None:
        return None
    
    # Define your portfolio weights for the assets in your CSV
    # Current assets: AAPL, MSFT, GOOGL, TSLA, SPY
    custom_weights = {
        'AAPL': 0.25,    # 25% Apple
        'MSFT': 0.20,    # 20% Microsoft
        'GOOGL': 0.15,   # 15% Google
        'TSLA': 0.10,    # 10% Tesla
        'SPY': 0.30      # 30% S&P 500 ETF
    }
    
    # Convert to array matching your CSV columns
    weights_array = [custom_weights.get(col, 0) for col in returns_data.columns]
    print(f"Portfolio weights: {dict(zip(returns_data.columns, weights_array))}")
    
    # Initialize risk model with your data
    risk_model = FinanceRiskModel()
    risk_model.load_portfolio_data(returns_data, weights_array)
    
    # Generate comprehensive risk report
    risk_model.generate_risk_report()
    
    # Credit risk analysis for your specific assets
    credit_ratings = {
        'AAPL': 'AA',     # Apple credit rating
        'MSFT': 'AAA',    # Microsoft credit rating  
        'GOOGL': 'AA',    # Google credit rating
        'TSLA': 'BB',     # Tesla (more speculative)
        'SPY': 'AAA'      # S&P 500 ETF (very safe)
    }
    
    print("\n" + "="*50)
    print("\n=== CREDIT RISK ANALYSIS ===")
    credit_risk = risk_model.credit_risk_model(credit_ratings)
    
    for asset, risk_data in credit_risk.items():
        print(f"{asset}:")
        print(f"  • Default Probability: {risk_data['probability_default']:.2%}")
        print(f"  • Expected Loss: {risk_data['expected_loss']:.2%}")
    
    # Liquidity analysis for your assets
    trading_volumes = {
        'AAPL': 80000000,    # Apple has high liquidity
        'MSFT': 50000000,    # Microsoft high liquidity
        'GOOGL': 40000000,   # Google good liquidity
        'TSLA': 30000000,    # Tesla moderate liquidity
        'SPY': 100000000     # SPY very high liquidity
    }
    
    print("\n=== LIQUIDITY ANALYSIS ===")
    liquidity_risk = risk_model.liquidity_risk_assessment(trading_volumes)
    
    for asset, liquidity_data in liquidity_risk.items():
        days = liquidity_data['estimated_liquidation_days']
        score = liquidity_data['liquidity_score']
        print(f"{asset}: Liquidity Score = {score:.2f}, Est. Liquidation = {days:.1f} days")
    
    # Custom stress testing for your portfolio
    stress_scenarios = {
        'Tech_Selloff': {
            'AAPL': -0.15, 'MSFT': -0.12, 'GOOGL': -0.18, 'TSLA': -0.25
        },
        'Market_Crash': {
            'AAPL': -0.20, 'MSFT': -0.18, 'GOOGL': -0.22, 'TSLA': -0.35, 'SPY': -0.25
        },
        'Interest_Rate_Shock': {
            'AAPL': -0.08, 'MSFT': -0.06, 'GOOGL': -0.07, 'TSLA': -0.12, 'SPY': -0.10
        }
    }
    
    print("\n=== STRESS TESTING YOUR PORTFOLIO ===")
    stress_results = risk_model.stress_testing(stress_scenarios)
    
    for scenario, result in stress_results.items():
        portfolio_impact = result['portfolio_return'] * 100  # Convert to percentage
        print(f"{scenario}: Portfolio Impact = {portfolio_impact:.2f}%")
    
    # Monte Carlo simulation
    print("\n=== MONTE CARLO SIMULATION ===")
    mc_results = risk_model.monte_carlo_simulation(n_simulations=5000, time_horizon=252)
    
    print(f"1-Year Outlook (5,000 simulations):")
    print(f"  • Expected Return: {mc_results['mean_return']:.2%}")
    print(f"  • Volatility: {mc_results['volatility']:.2%}")
    print(f"  • 95% VaR: {mc_results['var_95']:.2%}")
    print(f"  • 99% VaR: {mc_results['var_99']:.2%}")
    print(f"  • Probability of Loss: {mc_results['probability_loss']:.1%}")
    print(f"  • Worst Case: {mc_results['worst_case']:.2%}")
    print(f"  • Best Case: {mc_results['best_case']:.2%}")
    
    return risk_model

def quick_portfolio_summary(returns_data, weights_array):
    """
    Quick summary of your portfolio composition
    """
    print("\n=== YOUR PORTFOLIO SUMMARY ===")
    
    total_weight = sum(weights_array)
    if abs(total_weight - 1.0) > 0.01:
        print(f"⚠️  Warning: Weights sum to {total_weight:.3f}, should be 1.0")
    
    for i, (asset, weight) in enumerate(zip(returns_data.columns, weights_array)):
        avg_return = returns_data[asset].mean() * 252  # Annualized
        volatility = returns_data[asset].std() * np.sqrt(252)  # Annualized
        print(f"{asset}: {weight:.1%} weight, {avg_return:.1%} annual return, {volatility:.1%} volatility")

if __name__ == "__main__":
    # Run the complete analysis
    model = analyze_your_csv_portfolio()
    
    if model:
        print("\n" + "="*60)
        print("✅ ANALYSIS COMPLETE!")
        print("\nTo customize further:")
        print("1. Modify the portfolio weights in custom_weights")
        print("2. Update credit ratings for your assets") 
        print("3. Adjust trading volumes for liquidity analysis")
        print("4. Create new stress test scenarios")
        print("\nYour risk model is ready for live analysis! 📊")
