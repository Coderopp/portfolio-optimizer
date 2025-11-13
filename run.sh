#!/bin/bash

# Portfolio Optimization Setup and Run Script
# This script sets up the virtual environment and runs the portfolio optimizer

set -e  # Exit on any error

echo "=================================================="
echo "Portfolio Optimization - Setup & Run"
echo "=================================================="
echo ""

# Check if Python 3 is installed
if ! command -v python3 &> /dev/null; then
    echo "❌ Error: Python 3 is not installed. Please install Python 3.8 or higher."
    exit 1
fi

echo "✓ Python 3 found: $(python3 --version)"
echo ""

# Create virtual environment if it doesn't exist
if [ ! -d "venv" ]; then
    echo "📦 Creating virtual environment..."
    python3 -m venv venv
    echo "✓ Virtual environment created"
else
    echo "✓ Virtual environment already exists"
fi

echo ""

# Activate virtual environment
echo "🔄 Activating virtual environment..."
source venv/bin/activate
echo "✓ Virtual environment activated"

echo ""

# Upgrade pip
echo "📤 Upgrading pip..."
pip install --upgrade pip -q
echo "✓ pip upgraded"

echo ""

# Install requirements
if [ -f "requirements.txt" ]; then
    echo "📥 Installing dependencies from requirements.txt..."
    pip install -r requirements.txt
    echo "✓ Dependencies installed successfully"
else
    echo "❌ Error: requirements.txt not found in current directory"
    exit 1
fi

echo ""
echo "=================================================="
echo "🚀 Starting Portfolio Optimizer..."
echo "=================================================="
echo ""

# Run the portfolio optimizer
python portfolio_optimizer.py

echo ""
echo "=================================================="
echo "✓ Execution completed successfully!"
echo "=================================================="
