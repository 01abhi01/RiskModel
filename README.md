# 📊 Financial Risk Model

A comprehensive Python-based financial risk analysis framework for portfolio management, risk assessment, and stress testing.

## 🎯 Overview

This risk model provides professional-grade financial risk analysis capabilities including:
- **Value at Risk (VaR) & Conditional VaR calculations**
- **Monte Carlo simulations for scenario analysis** 
- **Credit risk modeling with default probabilities**
- **Portfolio correlation and diversification analysis**
- **Stress testing under custom scenarios**
- **Liquidity risk assessment**
- **GARCH volatility modeling**

## 📈 Key Features

### 🔍 Risk Metrics
- **Basic Risk Metrics**: Mean return, volatility, Sharpe ratio, skewness, kurtosis, max drawdown
- **Value at Risk**: Historical, parametric, and Monte Carlo methods
- **Conditional Value at Risk**: Expected loss beyond VaR threshold
- **Diversification Analysis**: Portfolio correlation and concentration risk

### 💰 Credit Risk
- **Credit rating mapping** to default probabilities (AAA to C ratings)
- **Recovery rate modeling** for loss given default scenarios
- **Expected loss calculations** across different time horizons

### 🎲 Simulation & Stress Testing
- **Monte Carlo simulations** with configurable parameters
- **Custom stress testing** scenarios (market crash, sector rotation, etc.)
- **GARCH volatility modeling** for advanced volatility forecasting

### 💧 Liquidity Analysis
- **Trading volume analysis** for position sizing
- **Liquidation time estimation** based on market impact
- **Liquidity scoring** for risk assessment

## 🚀 Quick Start

### Installation

```bash
# Clone the repository
git clone https://github.com/01abhi01/RiskModel.git
cd RiskModel

# Install required packages
pip install -r requirements.txt
```

### Basic Usage

```python
from finance_risk_model import FinanceRiskModel
import pandas as pd

# Load your portfolio data (CSV with daily returns)
returns_data = pd.read_csv('your_portfolio_returns.csv', index_col=0, parse_dates=True)

# Define portfolio weights
weights = [0.3, 0.25, 0.2, 0.15, 0.1]  # Must sum to 1.0

# Initialize and run risk model
risk_model = FinanceRiskModel()
risk_model.load_portfolio_data(returns_data, weights)

# Generate comprehensive risk report
risk_model.generate_risk_report()
```

## 📋 Data Format Requirements

Your CSV file should be formatted as follows:

```csv
Date,AAPL,MSFT,GOOGL,TSLA,SPY
2020-01-01,0.0123,-0.0045,0.0067,0.0234,-0.0012
2020-01-02,-0.0034,0.0078,-0.0012,0.0156,0.0089
2020-01-03,0.0056,0.0023,0.0089,-0.0067,0.0034
```

**Requirements:**
- First column: Dates (YYYY-MM-DD format)
- Other columns: Daily returns as decimals (0.01 = 1%)
- No missing values in the data
- Minimum 100 observations recommended

## 🛠️ Usage Examples

### 1. Basic Risk Analysis

```python
# Calculate basic metrics
metrics = risk_model.calculate_basic_metrics()
print(f"Portfolio Sharpe Ratio: {metrics['sharpe_ratio']:.4f}")
print(f"Maximum Drawdown: {metrics['max_drawdown']:.4f}")
```

### 2. Value at Risk Analysis

```python
# Calculate VaR using different methods
var_historical = risk_model.calculate_var_cvar(method='historical')
var_parametric = risk_model.calculate_var_cvar(method='parametric')
var_monte_carlo = risk_model.calculate_var_cvar(method='monte_carlo')

print(f"95% VaR (Historical): {var_historical['VaR_0.95']:.4f}")
```

### 3. Monte Carlo Simulation

```python
# Run Monte Carlo simulation for 1-year horizon
mc_results = risk_model.monte_carlo_simulation(
    n_simulations=10000, 
    time_horizon=252,  # 252 trading days = 1 year
    return_paths=True
)

print(f"Expected Return: {mc_results['mean_return']:.2%}")
print(f"Probability of Loss: {mc_results['probability_loss']:.1%}")
```

### 4. Credit Risk Assessment

```python
# Define credit ratings for your assets
credit_ratings = {
    'AAPL': 'AA',
    'MSFT': 'AAA', 
    'GOOGL': 'AA',
    'TSLA': 'BB',
    'SPY': 'AAA'
}

# Calculate credit risk
credit_risk = risk_model.credit_risk_model(credit_ratings)
for asset, risk in credit_risk.items():
    print(f"{asset}: {risk['probability_default']:.2%} default probability")
```

### 5. Stress Testing

```python
# Define stress scenarios
stress_scenarios = {
    'Market_Crash': {'AAPL': -0.20, 'MSFT': -0.18, 'SPY': -0.25},
    'Tech_Selloff': {'AAPL': -0.15, 'MSFT': -0.12, 'GOOGL': -0.18},
    'Interest_Rate_Shock': {'SPY': -0.10, 'AAPL': -0.08}
}

# Run stress tests
stress_results = risk_model.stress_testing(stress_scenarios)
for scenario, result in stress_results.items():
    print(f"{scenario}: {result['portfolio_return']:.2%} impact")
```

## 📁 File Structure

```
RiskModel/
├── README.md                      # This file
├── requirements.txt               # Python dependencies
├── finance_risk_model.py          # Core risk model class
├── load_custom_data.py           # Data loading utilities
├── analyze_your_csv.py           # CSV analysis example
├── your_data_template.py         # Simple template for custom data
├── how_csv_was_created.py        # Data generation examples
├── sample_portfolio_returns.csv  # Sample data for testing
└── sample_portfolio_returns_v2.csv # Alternative sample data
```

## 🔧 Advanced Features

### GARCH Volatility Modeling

```python
# Estimate time-varying volatility using GARCH
volatility = risk_model.garch_volatility_model(p=1, q=1)
```

### Correlation Analysis

```python
# Analyze portfolio diversification
corr_analysis = risk_model.correlation_risk_analysis()
print(f"Diversification Ratio: {corr_analysis['diversification_ratio']:.4f}")
```

### Liquidity Risk

```python
# Assess liquidity risk
trading_volumes = {
    'AAPL': 80000000,  # Average daily trading volume
    'MSFT': 50000000,
    'SPY': 100000000
}

liquidity_risk = risk_model.liquidity_risk_assessment(trading_volumes)
```

## 📊 Risk Metrics Explained

### Value at Risk (VaR)
- **Definition**: Maximum expected loss at a given confidence level
- **95% VaR of -2%**: 5% chance of losing more than 2% in one day
- **Methods**: Historical simulation, parametric (normal distribution), Monte Carlo

### Conditional Value at Risk (CVaR)
- **Definition**: Expected loss beyond the VaR threshold
- **Also known as**: Expected Shortfall (ES)
- **Interpretation**: Average loss in worst-case scenarios

### Sharpe Ratio
- **Definition**: Risk-adjusted return measure
- **Formula**: (Return - Risk-free rate) / Volatility
- **Interpretation**: Higher values indicate better risk-adjusted performance

### Maximum Drawdown
- **Definition**: Largest peak-to-trough decline
- **Interpretation**: Worst historical loss from any high point
- **Use case**: Understanding worst-case scenarios

## 🎯 Use Cases

### Portfolio Managers
- **Daily risk monitoring** and reporting
- **Portfolio optimization** using risk constraints
- **Client reporting** with comprehensive risk metrics

### Risk Analysts
- **Regulatory compliance** (Basel III, Solvency II)
- **Stress testing** for regulatory requirements
- **Risk limit monitoring** and alerting

### Individual Investors
- **Personal portfolio** risk assessment
- **Investment strategy** evaluation
- **Diversification analysis** for asset allocation

## ⚠️ Important Notes

### Data Quality
- Ensure your data is **clean and complete**
- Handle **corporate actions** (splits, dividends) appropriately
- Use **adjusted closing prices** for accurate returns

### Model Limitations
- **Past performance** doesn't guarantee future results
- **Normal distribution assumptions** may not hold during crisis periods
- **Correlation breakdown** can occur during market stress

### Risk Model Validation
- **Backtest** your risk models regularly
- **Compare** different VaR methods for consistency
- **Validate** stress test scenarios with historical events

## 🔄 Model Updates and Maintenance

### Regular Calibration
```python
# Recalibrate model parameters monthly
# Update correlation matrices quarterly
# Review stress scenarios annually
```

### Performance Monitoring
```python
# Track VaR exceptions (actual losses vs. predicted)
# Monitor model accuracy over time
# Document model changes and improvements
```

## 📈 Sample Output

```
=== COMPREHENSIVE RISK REPORT ===

BASIC RISK METRICS:
  Mean Return: 0.0012
  Volatility: 0.0089
  Sharpe Ratio: 0.1354
  Max Drawdown: -0.1338

VALUE AT RISK ANALYSIS:
  VaR_0.95: -0.0134
  CVaR_0.95: -0.0172
  VaR_0.99: -0.0196

MONTE CARLO SIMULATION (1 Year Horizon):
  Expected Return: 0.12%
  Volatility: 0.90%
  Probability of Loss: 44.5%
  Worst Case: -2.94%
  Best Case: 3.28%

CORRELATION ANALYSIS:
  Diversification Ratio: 2.24
  High Correlation Pairs: 0
```

## 🤝 Contributing

We welcome contributions! Please see our [Contributing Guidelines](CONTRIBUTING.md) for details.

### How to Contribute
1. **Fork** the repository
2. **Create** a feature branch (`git checkout -b feature/AmazingFeature`)
3. **Commit** your changes (`git commit -m 'Add some AmazingFeature'`)
4. **Push** to the branch (`git push origin feature/AmazingFeature`)
5. **Open** a Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🆘 Support

- **Documentation**: Check this README and code comments
- **Issues**: Report bugs via [GitHub Issues](https://github.com/01abhi01/RiskModel/issues)
- **Discussions**: Join our [GitHub Discussions](https://github.com/01abhi01/RiskModel/discussions)

## 🙏 Acknowledgments

- **Financial Risk Management** concepts from industry best practices
- **Quantitative Finance** methodologies from academic research
- **Open Source Community** for Python financial libraries

## 📚 References

- Hull, J. C. (2018). *Risk Management and Financial Institutions*
- Jorion, P. (2007). *Value at Risk: The New Benchmark for Managing Financial Risk*
- McNeil, A. J., Frey, R., & Embrechts, P. (2015). *Quantitative Risk Management*

---

**⭐ If you find this project useful, please consider giving it a star!**

**🔗 Connect with us:** [GitHub](https://github.com/01abhi01) | [LinkedIn](https://linkedin.com/in/yourprofile)
