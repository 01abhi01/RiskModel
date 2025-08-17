import numpy as np
import pandas as pd
from scipy import stats
from scipy.optimize import minimize
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime, timedelta
import warnings
warnings.filterwarnings('ignore')

class FinanceRiskModel:
    """
    Comprehensive Finance Risk Model
    Includes Market Risk, Credit Risk, and Portfolio Risk Analytics
    """
    
    def __init__(self):
        self.portfolio_data = None
        self.risk_factors = {}
        self.model_params = {}
        
    def load_portfolio_data(self, returns_data, weights=None):
        """
        Load portfolio returns data
        returns_data: DataFrame with asset returns (columns = assets, rows = time periods)
        weights: Portfolio weights (if None, assumes equal weights)
        """
        self.portfolio_data = returns_data.copy()
        
        if weights is None:
            weights = np.ones(len(returns_data.columns)) / len(returns_data.columns)
        
        self.weights = np.array(weights)
        self.portfolio_returns = (returns_data * self.weights).sum(axis=1)
        
        print(f"Portfolio loaded: {len(returns_data.columns)} assets, {len(returns_data)} observations")
        
    def calculate_basic_metrics(self):
        """Calculate basic risk metrics"""
        if self.portfolio_data is None:
            raise ValueError("No portfolio data loaded")
            
        returns = self.portfolio_returns
        
        metrics = {
            'mean_return': returns.mean(),
            'volatility': returns.std(),
            'sharpe_ratio': returns.mean() / returns.std() if returns.std() > 0 else 0,
            'skewness': stats.skew(returns),
            'kurtosis': stats.kurtosis(returns),
            'max_drawdown': self._calculate_max_drawdown(returns)
        }
        
        return metrics
    
    def _calculate_max_drawdown(self, returns):
        """Calculate maximum drawdown"""
        cumulative = (1 + returns).cumprod()
        running_max = cumulative.expanding().max()
        drawdown = (cumulative - running_max) / running_max
        return drawdown.min()
    
    def calculate_var_cvar(self, confidence_levels=[0.95, 0.99], method='historical'):
        """
        Calculate Value at Risk and Conditional Value at Risk
        Methods: 'historical', 'parametric', 'monte_carlo'
        """
        returns = self.portfolio_returns
        results = {}
        
        for conf_level in confidence_levels:
            alpha = 1 - conf_level
            
            if method == 'historical':
                var = np.percentile(returns, alpha * 100)
                cvar = returns[returns <= var].mean()
                
            elif method == 'parametric':
                mu, sigma = returns.mean(), returns.std()
                var = mu + sigma * stats.norm.ppf(alpha)
                cvar = mu + sigma * stats.norm.pdf(stats.norm.ppf(alpha)) / alpha
                
            elif method == 'monte_carlo':
                mu, sigma = returns.mean(), returns.std()
                simulated_returns = np.random.normal(mu, sigma, 10000)
                var = np.percentile(simulated_returns, alpha * 100)
                cvar = simulated_returns[simulated_returns <= var].mean()
            
            results[f'VaR_{conf_level}'] = var
            results[f'CVaR_{conf_level}'] = cvar
        
        return results
    
    def garch_volatility_model(self, returns=None, p=1, q=1):
        """
        Simple GARCH(p,q) volatility model implementation
        """
        if returns is None:
            returns = self.portfolio_returns
        
        returns = np.array(returns)
        n = len(returns)
        
        # Initialize parameters
        omega = 0.01
        alpha = np.ones(q) * 0.05
        beta = np.ones(p) * 0.9
        
        # Initialize conditional variance
        sigma2 = np.zeros(n)
        sigma2[0] = np.var(returns)
        
        # GARCH iteration
        for t in range(1, n):
            sigma2[t] = omega
            
            # ARCH terms
            for i in range(min(q, t)):
                sigma2[t] += alpha[i] * returns[t-1-i]**2
            
            # GARCH terms
            for j in range(min(p, t)):
                sigma2[t] += beta[j] * sigma2[t-1-j]
        
        return np.sqrt(sigma2)
    
    def monte_carlo_simulation(self, n_simulations=10000, time_horizon=252, return_paths=False):
        """
        Monte Carlo simulation for portfolio risk
        time_horizon: number of days (252 = 1 year)
        """
        if self.portfolio_data is None:
            raise ValueError("No portfolio data loaded")
            
        # Estimate parameters from historical data
        mu = self.portfolio_returns.mean()
        sigma = self.portfolio_returns.std()
        
        # Generate random shocks
        random_shocks = np.random.normal(0, 1, (n_simulations, time_horizon))
        
        # Simulate price paths
        dt = 1/252  # Daily time step
        price_paths = np.zeros((n_simulations, time_horizon + 1))
        price_paths[:, 0] = 100  # Initial price
        
        for t in range(time_horizon):
            price_paths[:, t+1] = price_paths[:, t] * np.exp(
                (mu - 0.5 * sigma**2) * dt + sigma * np.sqrt(dt) * random_shocks[:, t]
            )
        
        # Calculate returns
        final_returns = (price_paths[:, -1] - price_paths[:, 0]) / price_paths[:, 0]
        
        results = {
            'mean_return': final_returns.mean(),
            'volatility': final_returns.std(),
            'var_95': np.percentile(final_returns, 5),
            'var_99': np.percentile(final_returns, 1),
            'probability_loss': (final_returns < 0).mean(),
            'worst_case': final_returns.min(),
            'best_case': final_returns.max()
        }
        
        if return_paths:
            results['price_paths'] = price_paths
            results['final_returns'] = final_returns
            
        return results
    
    def credit_risk_model(self, credit_ratings, recovery_rates=None, time_horizon=1):
        """
        Simple credit risk model using probability of default
        credit_ratings: dict with asset names and their credit ratings
        recovery_rates: expected recovery in case of default
        """
        # Default probabilities by rating (1-year, typical values)
        default_probs = {
            'AAA': 0.0002, 'AA': 0.0005, 'A': 0.0015, 'BBB': 0.004,
            'BB': 0.02, 'B': 0.08, 'CCC': 0.25, 'CC': 0.40, 'C': 0.60
        }
        
        if recovery_rates is None:
            recovery_rates = {asset: 0.4 for asset in credit_ratings.keys()}  # 40% recovery
        
        credit_risk = {}
        for asset, rating in credit_ratings.items():
            pd = default_probs.get(rating, 0.1)  # Default to 10% if rating not found
            recovery = recovery_rates.get(asset, 0.4)
            expected_loss = pd * (1 - recovery) * time_horizon
            
            credit_risk[asset] = {
                'probability_default': pd,
                'recovery_rate': recovery,
                'expected_loss': expected_loss
            }
        
        return credit_risk
    
    def correlation_risk_analysis(self):
        """Analyze correlation risk in the portfolio"""
        if self.portfolio_data is None:
            raise ValueError("No portfolio data loaded")
            
        correlation_matrix = self.portfolio_data.corr()
        
        # Find highly correlated pairs
        high_corr_pairs = []
        n_assets = len(correlation_matrix)
        
        for i in range(n_assets):
            for j in range(i+1, n_assets):
                corr = correlation_matrix.iloc[i, j]
                if abs(corr) > 0.7:  # Threshold for high correlation
                    high_corr_pairs.append({
                        'asset1': correlation_matrix.index[i],
                        'asset2': correlation_matrix.index[j],
                        'correlation': corr
                    })
        
        # Calculate diversification ratio
        portfolio_volatility = self.portfolio_returns.std()
        weighted_avg_volatility = (self.weights * self.portfolio_data.std()).sum()
        diversification_ratio = weighted_avg_volatility / portfolio_volatility
        
        return {
            'correlation_matrix': correlation_matrix,
            'high_correlation_pairs': high_corr_pairs,
            'diversification_ratio': diversification_ratio
        }
    
    def stress_testing(self, stress_scenarios):
        """
        Perform stress testing under various scenarios
        stress_scenarios: dict with scenario names and corresponding market shocks
        """
        if self.portfolio_data is None:
            raise ValueError("No portfolio data loaded")
            
        results = {}
        
        for scenario_name, shocks in stress_scenarios.items():
            stressed_returns = self.portfolio_data.copy()
            
            # Apply shocks to each asset
            for asset, shock in shocks.items():
                if asset in stressed_returns.columns:
                    stressed_returns[asset] += shock
            
            # Calculate portfolio impact
            stressed_portfolio_return = (stressed_returns * self.weights).sum(axis=1).iloc[-1]
            
            results[scenario_name] = {
                'portfolio_return': stressed_portfolio_return,
                'individual_impacts': {asset: shock for asset, shock in shocks.items()}
            }
        
        return results
    
    def liquidity_risk_assessment(self, trading_volumes, daily_volume_ratio=0.1):
        """
        Assess liquidity risk based on trading volumes
        daily_volume_ratio: maximum daily trading as % of average volume
        """
        liquidity_scores = {}
        
        for asset, avg_volume in trading_volumes.items():
            # Simple liquidity score (higher is better)
            liquidity_score = min(avg_volume / 1000000, 1.0)  # Normalize to millions
            
            # Estimate liquidation time (days to exit position)
            position_size = 1000000  # Assume $1M position
            max_daily_trade = avg_volume * daily_volume_ratio
            liquidation_days = position_size / max_daily_trade if max_daily_trade > 0 else float('inf')
            
            liquidity_scores[asset] = {
                'liquidity_score': liquidity_score,
                'avg_daily_volume': avg_volume,
                'estimated_liquidation_days': liquidation_days
            }
        
        return liquidity_scores
    
    def generate_risk_report(self):
        """Generate comprehensive risk report"""
        if self.portfolio_data is None:
            raise ValueError("No portfolio data loaded")
            
        print("=== COMPREHENSIVE RISK REPORT ===\n")
        
        # Basic metrics
        basic_metrics = self.calculate_basic_metrics()
        print("BASIC RISK METRICS:")
        for metric, value in basic_metrics.items():
            print(f"  {metric.replace('_', ' ').title()}: {value:.4f}")
        
        print("\n" + "="*50)
        
        # VaR and CVaR
        var_results = self.calculate_var_cvar()
        print("\nVALUE AT RISK ANALYSIS:")
        for metric, value in var_results.items():
            print(f"  {metric}: {value:.4f}")
        
        print("\n" + "="*50)
        
        # Monte Carlo simulation
        mc_results = self.monte_carlo_simulation()
        print("\nMONTE CARLO SIMULATION (1 Year Horizon):")
        for metric, value in mc_results.items():
            if isinstance(value, (int, float)):
                print(f"  {metric.replace('_', ' ').title()}: {value:.4f}")
        
        print("\n" + "="*50)
        
        # Correlation analysis
        corr_analysis = self.correlation_risk_analysis()
        print(f"\nCORRELATION ANALYSIS:")
        print(f"  Diversification Ratio: {corr_analysis['diversification_ratio']:.4f}")
        print(f"  High Correlation Pairs: {len(corr_analysis['high_correlation_pairs'])}")
        
        if corr_analysis['high_correlation_pairs']:
            print("  Highly Correlated Assets:")
            for pair in corr_analysis['high_correlation_pairs'][:5]:  # Show top 5
                print(f"    {pair['asset1']} - {pair['asset2']}: {pair['correlation']:.3f}")

# Example usage and demonstration
def demonstrate_risk_model():
    """Demonstrate the risk model with sample data"""
    
    # Generate sample portfolio data
    np.random.seed(42)
    dates = pd.date_range(start='2020-01-01', end='2024-01-01', freq='D')
    n_assets = 5
    
    # Generate correlated returns
    returns_data = pd.DataFrame(
        np.random.multivariate_normal(
            mean=[0.0005] * n_assets,  # Daily returns ~0.05%
            cov=np.eye(n_assets) * 0.01 + np.ones((n_assets, n_assets)) * 0.002,
            size=len(dates)
        ),
        index=dates,
        columns=['Stock_A', 'Stock_B', 'Bond_C', 'REIT_D', 'Commodity_E']
    )
    
    # Initialize and run risk model
    risk_model = FinanceRiskModel()
    risk_model.load_portfolio_data(returns_data)
    
    # Generate comprehensive report
    risk_model.generate_risk_report()
    
    # Example stress testing
    stress_scenarios = {
        'Market_Crash': {'Stock_A': -0.20, 'Stock_B': -0.25, 'REIT_D': -0.15},
        'Interest_Rate_Spike': {'Bond_C': -0.10, 'REIT_D': -0.08},
        'Commodity_Crisis': {'Commodity_E': -0.30}
    }
    
    print("\n" + "="*50)
    print("\nSTRESS TESTING RESULTS:")
    stress_results = risk_model.stress_testing(stress_scenarios)
    for scenario, result in stress_results.items():
        print(f"  {scenario}: Portfolio Return = {result['portfolio_return']:.4f}")
    
    return risk_model

# Run demonstration if script is executed directly
if __name__ == "__main__":
    model = demonstrate_risk_model()
    print("\n=== Risk Model Ready for Use ===")
    print("Use model.generate_risk_report() for full analysis")
    print("Use model.calculate_var_cvar() for VaR calculations")
    print("Use model.monte_carlo_simulation() for scenario analysis")
