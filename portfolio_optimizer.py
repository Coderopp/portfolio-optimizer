"""
Portfolio Optimization using Modern Portfolio Theory
Efficient Frontier & Capital Market Line visualization
"""

import yfinance as yf
import pandas as pd
from pypfopt import EfficientFrontier, risk_models, expected_returns, plotting
import matplotlib.pyplot as plt
import numpy as np
from typing import Tuple, Dict
import os
from datetime import datetime


# ============================================================================
# Output Directory Management
# ============================================================================

def create_output_directory() -> str:
    """
    Create output directory for saving graphs and reports.
    
    Returns:
        Path to the output directory
    """
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    output_dir = f"portfolio_analysis_{timestamp}"
    os.makedirs(output_dir, exist_ok=True)
    print(f"📁 Output directory created: {output_dir}\n")
    return output_dir


# ============================================================================
# Data Fetching Functions
# ============================================================================

def fetch_price_data(tickers: list, period: str = "5y") -> pd.DataFrame:
    """
    Fetch historical price data for given tickers.
    
    Args:
        tickers: List of ticker symbols
        period: Historical period (default: "5y")
    
    Returns:
        DataFrame with closing prices, NaN columns removed
    """
    print(f"Fetching data for {len(tickers)} tickers over {period}...")
    prices = yf.download(tickers, period=period, progress=False)["Close"]
    prices = prices.dropna(axis='columns')
    print(f"✓ Data fetched successfully. Shape: {prices.shape}")
    return prices


# ============================================================================
# Return & Risk Calculation Functions
# ============================================================================

def calculate_expected_returns_and_covariance(prices: pd.DataFrame) -> Tuple[pd.Series, pd.DataFrame]:
    """
    Calculate expected returns and covariance matrix from price data.
    
    Args:
        prices: DataFrame of historical closing prices
    
    Returns:
        Tuple of (expected returns Series, covariance matrix DataFrame)
    """
    mu = expected_returns.mean_historical_return(prices)
    S = risk_models.sample_cov(prices)
    print(f"✓ Calculated returns and covariance matrix")
    return mu, S


# ============================================================================
# Portfolio Optimization Functions
# ============================================================================

def optimize_min_volatility(mu: pd.Series, S: pd.DataFrame) -> Dict:
    """
    Find the portfolio with minimum volatility.
    
    Args:
        mu: Expected returns Series
        S: Covariance matrix
    
    Returns:
        Dictionary with weights, return, risk, and cleaned weights
    """
    print("\nOptimizing Minimum Volatility Portfolio...")
    ef_min_vol = EfficientFrontier(mu, S, weight_bounds=(0, 1), solver="SCS")
    weights = ef_min_vol.min_volatility()
    ret, risk, _ = ef_min_vol.portfolio_performance()
    cleaned_weights = ef_min_vol.clean_weights()
    
    print(f"✓ Min Volatility - Return: {ret*100:.2f}%, Risk: {risk*100:.2f}%")
    
    return {
        'weights': weights,
        'return': ret,
        'risk': risk,
        'cleaned_weights': cleaned_weights
    }


def optimize_max_sharpe(mu: pd.Series, S: pd.DataFrame, risk_free_rate: float) -> Dict:
    """
    Find the portfolio with maximum Sharpe ratio (optimal portfolio).
    
    Args:
        mu: Expected returns Series
        S: Covariance matrix
        risk_free_rate: Risk-free rate for Sharpe calculation
    
    Returns:
        Dictionary with weights, return, risk, and cleaned weights
    """
    print("Optimizing Maximum Sharpe Ratio Portfolio...")
    ef_optimal = EfficientFrontier(mu, S, weight_bounds=(0, 1), solver="SCS")
    weights = ef_optimal.max_sharpe(risk_free_rate=risk_free_rate)
    ret, risk, _ = ef_optimal.portfolio_performance()
    cleaned_weights = ef_optimal.clean_weights()
    
    print(f"✓ Max Sharpe - Return: {ret*100:.2f}%, Risk: {risk*100:.2f}%")
    
    return {
        'weights': weights,
        'return': ret,
        'risk': risk,
        'cleaned_weights': cleaned_weights
    }


# ============================================================================
# Visualization Functions
# ============================================================================

def plot_efficient_frontier(mu: pd.Series, S: pd.DataFrame, 
                            min_vol_portfolio: Dict, optimal_portfolio: Dict,
                            risk_free_rate: float, output_dir: str,
                            title: str = "Efficient Frontier & CML") -> None:
    """
    Plot the efficient frontier with minimum volatility and optimal portfolios.
    
    Args:
        mu: Expected returns Series
        S: Covariance matrix
        min_vol_portfolio: Dictionary with min volatility portfolio data
        optimal_portfolio: Dictionary with optimal portfolio data
        risk_free_rate: Risk-free rate for CML
        output_dir: Directory to save the plot
        title: Plot title
    """
    fig, ax = plt.subplots(figsize=(12, 7))
    
    # Plot efficient frontier
    ef = EfficientFrontier(mu, S, weight_bounds=(0, 1), solver="SCS")
    plotting.plot_efficient_frontier(ef, ax=ax, show_assets=False)
    
    # Plot minimum volatility portfolio
    ax.scatter(min_vol_portfolio['risk'], min_vol_portfolio['return'], 
              marker="*", s=300, color="green", label="Minimum Volatility", zorder=5)
    
    # Plot optimal portfolio (maximum Sharpe)
    ax.scatter(optimal_portfolio['risk'], optimal_portfolio['return'], 
              marker="*", s=300, color="red", label="Optimal Portfolio (Max Sharpe)", zorder=5)
    
    # Plot Capital Market Line
    cml_x = [0, optimal_portfolio['risk'] * 1.2]
    cml_y = [risk_free_rate, 
             risk_free_rate + (optimal_portfolio['return'] - risk_free_rate) / optimal_portfolio['risk'] * cml_x[1]]
    ax.plot(cml_x, cml_y, linestyle="--", color="red", linewidth=2, label="Capital Market Line")
    
    # Formatting
    ax.set_xlim(left=0)
    ax.set_title(title, fontsize=14, fontweight='bold')
    ax.set_xlabel("Annualized Volatility (Risk)", fontsize=11)
    ax.set_ylabel("Annualized Return", fontsize=11)
    ax.legend(fontsize=10)
    ax.grid(True, alpha=0.3)
    
    plt.tight_layout()
    
    # Save plot
    filepath = os.path.join(output_dir, "01_efficient_frontier.png")
    plt.savefig(filepath, dpi=300, bbox_inches='tight')
    print(f"✓ Saved: {filepath}")
    
    plt.show()


def plot_portfolio_weights(min_vol_portfolio: Dict, optimal_portfolio: Dict, 
                           tickers: list, output_dir: str) -> None:
    """
    Plot weight allocation for both portfolios side by side.
    
    Args:
        min_vol_portfolio: Dictionary with min volatility portfolio data
        optimal_portfolio: Dictionary with optimal portfolio data
        tickers: List of ticker symbols
        output_dir: Directory to save the plot
    """
    fig, axes = plt.subplots(1, 2, figsize=(14, 6))
    
    # Minimum Volatility Portfolio
    min_vol_weights = min_vol_portfolio['cleaned_weights']
    non_zero_min = {k: v for k, v in min_vol_weights.items() if v > 0.001}
    
    axes[0].bar(range(len(non_zero_min)), list(non_zero_min.values()), color='green', alpha=0.7)
    axes[0].set_xticks(range(len(non_zero_min)))
    axes[0].set_xticklabels(list(non_zero_min.keys()), rotation=45)
    axes[0].set_title("Minimum Volatility Portfolio\nWeights", fontsize=12, fontweight='bold')
    axes[0].set_ylabel("Weight (%)")
    axes[0].grid(True, alpha=0.3, axis='y')
    
    # Optimal Portfolio
    opt_weights = optimal_portfolio['cleaned_weights']
    non_zero_opt = {k: v for k, v in opt_weights.items() if v > 0.001}
    
    axes[1].bar(range(len(non_zero_opt)), list(non_zero_opt.values()), color='red', alpha=0.7)
    axes[1].set_xticks(range(len(non_zero_opt)))
    axes[1].set_xticklabels(list(non_zero_opt.keys()), rotation=45)
    axes[1].set_title("Optimal Portfolio (Max Sharpe)\nWeights", fontsize=12, fontweight='bold')
    axes[1].set_ylabel("Weight (%)")
    axes[1].grid(True, alpha=0.3, axis='y')
    
    plt.tight_layout()
    
    # Save plot
    filepath = os.path.join(output_dir, "02_portfolio_weights.png")
    plt.savefig(filepath, dpi=300, bbox_inches='tight')
    print(f"✓ Saved: {filepath}")
    
    plt.show()


def plot_risk_return_metrics(min_vol_portfolio: Dict, optimal_portfolio: Dict, 
                             risk_free_rate: float, output_dir: str) -> None:
    """
    Plot risk-return metrics comparison.
    
    Args:
        min_vol_portfolio: Dictionary with min volatility portfolio data
        optimal_portfolio: Dictionary with optimal portfolio data
        risk_free_rate: Risk-free rate
        output_dir: Directory to save the plot
    """
    fig, axes = plt.subplots(1, 2, figsize=(12, 5))
    
    # Risk-Return Comparison
    portfolios = ['Min Volatility', 'Optimal (Max Sharpe)']
    returns = [min_vol_portfolio['return'] * 100, optimal_portfolio['return'] * 100]
    risks = [min_vol_portfolio['risk'] * 100, optimal_portfolio['risk'] * 100]
    
    x = np.arange(len(portfolios))
    width = 0.35
    
    axes[0].bar(x - width/2, returns, width, label='Expected Return', color='skyblue')
    axes[0].bar(x + width/2, risks, width, label='Risk (Volatility)', color='salmon')
    axes[0].set_xticks(x)
    axes[0].set_xticklabels(portfolios)
    axes[0].set_ylabel("Percentage (%)", fontsize=11)
    axes[0].set_title("Return vs Risk Comparison", fontsize=12, fontweight='bold')
    axes[0].legend()
    axes[0].grid(True, alpha=0.3, axis='y')
    
    # Sharpe Ratio Comparison
    sharpe_min = (min_vol_portfolio['return'] - risk_free_rate) / min_vol_portfolio['risk']
    sharpe_opt = (optimal_portfolio['return'] - risk_free_rate) / optimal_portfolio['risk']
    sharpe_ratios = [sharpe_min, sharpe_opt]
    
    axes[1].bar(portfolios, sharpe_ratios, color=['green', 'red'], alpha=0.7)
    axes[1].set_ylabel("Sharpe Ratio", fontsize=11)
    axes[1].set_title("Sharpe Ratio Comparison", fontsize=12, fontweight='bold')
    axes[1].grid(True, alpha=0.3, axis='y')
    
    plt.tight_layout()
    
    # Save plot
    filepath = os.path.join(output_dir, "03_risk_return_metrics.png")
    plt.savefig(filepath, dpi=300, bbox_inches='tight')
    print(f"✓ Saved: {filepath}")
    
    plt.show()


# ============================================================================
# Reporting Functions
# ============================================================================

def print_portfolio_summary(portfolio: Dict, portfolio_name: str, tickers: list) -> None:
    """
    Print detailed portfolio summary.
    
    Args:
        portfolio: Dictionary with portfolio data
        portfolio_name: Name of the portfolio
        tickers: List of ticker symbols
    """
    print(f"\n{'='*60}")
    print(f"{portfolio_name}")
    print(f"{'='*60}")
    print(f"Expected Annual Return: {portfolio['return']*100:.2f}%")
    print(f"Annualized Volatility (Risk): {portfolio['risk']*100:.2f}%")
    print(f"\nAllocations:")
    print("-" * 60)
    
    weights_df = pd.Series(portfolio['cleaned_weights'])
    weights_df = weights_df[weights_df > 0.001].sort_values(ascending=False)
    
    for ticker, weight in weights_df.items():
        print(f"{ticker:20s} {weight*100:6.2f}%")


# ============================================================================
# Main Execution
# ============================================================================

def main():
    """Main execution function."""
    
    # Configuration
    tickers = [
        "KOTAKBANK.NS", "BAJFINANCE.NS", "ASIANPAINT.NS", "SUNPHARMA.NS", "MARUTI.NS",
        "TATAMOTORS.NS", "WIPRO.NS", "JSWSTEEL.NS", "TITAN.NS", "NESTLEIND.NS"
    ]
    risk_free_rate = 0.065
    
    # Create output directory
    output_dir = create_output_directory()
    
    # Step 1: Fetch data
    prices = fetch_price_data(tickers, period="5y")
    
    # Step 2: Calculate returns and covariance
    mu, S = calculate_expected_returns_and_covariance(prices)
    
    # Step 3: Optimize portfolios
    min_vol_portfolio = optimize_min_volatility(mu, S)
    optimal_portfolio = optimize_max_sharpe(mu, S, risk_free_rate)
    
    # Step 4: Print summaries
    print_portfolio_summary(min_vol_portfolio, "MINIMUM VOLATILITY PORTFOLIO", tickers)
    print_portfolio_summary(optimal_portfolio, "OPTIMAL PORTFOLIO (MAX SHARPE)", tickers)
    
    # Step 5: Visualizations
    print("\n📊 Generating visualizations...")
    plot_efficient_frontier(mu, S, min_vol_portfolio, optimal_portfolio, 
                           risk_free_rate, output_dir,
                           title="Efficient Frontier & CML (Indian Stocks)")
    plot_portfolio_weights(min_vol_portfolio, optimal_portfolio, tickers, output_dir)
    plot_risk_return_metrics(min_vol_portfolio, optimal_portfolio, risk_free_rate, output_dir)
    
    print(f"\n✓ Analysis complete!")
    print(f"📁 All graphs saved to: {output_dir}")


if __name__ == "__main__":
    main()
