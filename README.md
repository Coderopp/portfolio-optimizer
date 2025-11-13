# Portfolio Optimization Tool

A Python-based tool for modern portfolio theory analysis using Indian stock market data. This tool calculates the efficient frontier, finds minimum volatility and optimal (maximum Sharpe ratio) portfolios, and generates comprehensive visualizations.

## 📋 Features

- **Efficient Frontier Analysis** - Visualizes all possible optimal portfolio combinations
- **Minimum Volatility Portfolio** - Finds the portfolio with lowest risk
- **Optimal Portfolio** - Calculates the tangency portfolio (maximum Sharpe ratio)
- **Capital Market Line (CML)** - Shows the risk-return tradeoff
- **Portfolio Weights Visualization** - Compare allocations across portfolios
- **Risk-Return Metrics** - Compare expected returns, volatility, and Sharpe ratios
- **Automated Report Generation** - Saves all charts as high-resolution PNG files
- **Timestamped Outputs** - Organized folder structure for each analysis run

## 🛠️ Prerequisites

- **Python 3.8 or higher**
- **pip** (Python package manager)
- **Linux/macOS/Windows** with bash support

## 📥 Installation & Quick Start

### Option 1: Automated Setup (Recommended)

```bash
# Navigate to the project directory
cd /home/pranav/Desktop/Financial

# Make the script executable
chmod +x run.sh

# Run the setup and analysis
./run.sh
```

The script will:
1. Check for Python 3
2. Create a virtual environment
3. Install all dependencies from `requirements.txt`
4. Run the portfolio optimizer
5. Generate and save all visualizations

### Option 2: Manual Setup

```bash
# Create virtual environment
python3 -m venv venv

# Activate virtual environment
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run the optimizer
python portfolio_optimizer.py
```

## 📦 Dependencies

All dependencies are listed in `requirements.txt`:

- **yfinance** - Download historical stock data
- **pandas** - Data manipulation and analysis
- **pyportfolioopt** - Portfolio optimization algorithms
- **matplotlib** - Data visualization
- **numpy** - Numerical computing
- **scipy** - Scientific computing
- **scikit-learn** - Machine learning utilities
- **cvxpy** - Convex optimization

## 📊 Output Files

After running the script, a timestamped folder is created containing:

```
portfolio_analysis_20251113_150000/
├── 01_efficient_frontier.png          # Efficient frontier with CML
├── 02_portfolio_weights.png           # Weight allocation comparison
└── 03_risk_return_metrics.png         # Risk-return and Sharpe ratio metrics
```

Each chart is saved in high resolution (300 DPI) for printing and presentations.

## 🎯 Stock Universe

The tool analyzes 10 major Indian stocks:

1. **KOTAKBANK.NS** - Kotak Mahindra Bank
2. **BAJFINANCE.NS** - Bajaj Finance
3. **ASIANPAINT.NS** - Asian Paints
4. **SUNPHARMA.NS** - Sun Pharmaceutical
5. **MARUTI.NS** - Maruti Suzuki
6. **TATAMOTORS.NS** - Tata Motors
7. **WIPRO.NS** - Wipro
8. **JSWSTEEL.NS** - JSW Steel
9. **TITAN.NS** - Titan Company
10. **NESTLEIND.NS** - Nestle India

### Modifying the Stock List

Edit `portfolio_optimizer.py` and update the `tickers` list in the `main()` function:

```python
tickers = [
    "TICKER1.NS",
    "TICKER2.NS",
    # ... add more tickers
]
```

## 📈 Understanding the Output

### Efficient Frontier Chart
- **Curve** - All efficient portfolios with different risk-return combinations
- **Green Star (★)** - Minimum volatility portfolio
- **Red Star (★)** - Optimal portfolio (maximum Sharpe ratio)
- **Red Dashed Line** - Capital Market Line (CML)

### Portfolio Weights
- **Left Chart** - Allocation weights for minimum volatility portfolio
- **Right Chart** - Allocation weights for optimal portfolio
- Only displays holdings ≥ 0.1%

### Risk-Return Metrics
- **Left Chart** - Compares expected return and volatility
- **Right Chart** - Sharpe ratio comparison (higher is better)

## 🔧 Configuration

### Risk-Free Rate

Edit the `risk_free_rate` variable in `portfolio_optimizer.py`:

```python
risk_free_rate = 0.065  # 6.5% - adjust as needed
```

### Historical Period

Modify the period in the `main()` function:

```python
prices = fetch_price_data(tickers, period="5y")  # Options: "1y", "5y", "10y", etc.
```

### Output Directory

Output folder location is set in `create_output_directory()`:

```python
output_dir = f"portfolio_analysis_{timestamp}"
```

## 📚 Code Structure

```
portfolio_optimizer.py
├── Output Directory Management
│   └── create_output_directory()
├── Data Fetching
│   └── fetch_price_data()
├── Analysis
│   └── calculate_expected_returns_and_covariance()
├── Optimization
│   ├── optimize_min_volatility()
│   └── optimize_max_sharpe()
├── Visualizations
│   ├── plot_efficient_frontier()
│   ├── plot_portfolio_weights()
│   └── plot_risk_return_metrics()
├── Reporting
│   └── print_portfolio_summary()
└── Main Execution
    └── main()
```

## 🐛 Troubleshooting

### Error: "Python 3 is not installed"
- Install Python 3.8+ from [python.org](https://www.python.org)

### Error: "requirements.txt not found"
- Ensure you're running the script from the correct directory
- Check that `requirements.txt` exists in the same folder

### Error: "No module named 'yfinance'"
- Run: `pip install -r requirements.txt`

### Error: "No data for ticker"
- Verify ticker symbols are correct (e.g., use `.NS` for NSE stocks)
- Check internet connection
- Ensure the historical period contains sufficient data

### Slow Execution
- First run installs dependencies (1-5 minutes)
- Data download depends on internet speed
- Optimization typically completes in 10-30 seconds

## 💡 Tips

1. **Run at market hours** - Better data availability during trading hours
2. **Use recent data** - Adjust the period parameter for current market conditions
3. **Customize stocks** - Modify the ticker list for sector-specific analysis
4. **Archive results** - Keep timestamped folders for historical comparison
5. **Adjust risk-free rate** - Use current government bond yields for accuracy

## 📖 Modern Portfolio Theory Background

- **Efficient Frontier** - Set of optimal portfolios offering maximum return for given risk
- **Sharpe Ratio** - Risk-adjusted return metric (Return - Risk-Free Rate) / Volatility
- **Capital Market Line** - Shows best risk-return tradeoff using a risk-free asset
- **Minimum Volatility Portfolio** - Lowest risk portfolio; may have lower returns
- **Optimal Portfolio** - Tangency portfolio; best risk-adjusted returns

## 📝 License

This project is provided as-is for educational and analysis purposes.

## 🤝 Support

For issues or questions:
1. Check the Troubleshooting section
2. Verify all dependencies are installed
3. Ensure internet connection for data download
4. Check ticker symbols and historical periods

---

**Version:** 1.0  
**Last Updated:** November 13, 2025  
**Python Version Required:** 3.8+
