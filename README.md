# Open Portfolio Optimizer

![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)
![Python](https://img.shields.io/badge/Python-3.10%2B-green.svg)
![Status](https://img.shields.io/badge/Status-Active%20Development-orange.svg)

An open-source, data-driven portfolio optimization platform built to bring institutional-grade risk management and modern quantitative models to everyday retail investors, finance students, and independent researchers—completely free of charge.

---

## 🎯 Why This Project Exists

High-quality portfolio optimization and risk analytics tools are largely locked behind expensive institutional paywalls, while existing open-source financial libraries are typically script-heavy and inaccessible to non-programmers. As a result, ordinary investors trying to protect their savings from market volatility often rely on guesswork rather than disciplined quantitative methods.

Originating from PhD research in Finance, **Open Portfolio Optimizer** bridges this gap by combining classical portfolio theory with modern machine-learning techniques in a transparent, reproducible, and user-friendly web application.

---

## ✨ Key Features

- **Multi-Method Optimization Engine:** Compare and construct portfolios using multiple quantitative frameworks side by side:
  - Markowitz Mean-Variance Optimization (Efficient Frontier)
  - Maximum Sharpe Ratio
  - Minimum Volatility
  - Risk Parity
  - Additional modern and ML-driven allocation models (in active development)
- **Multi-Asset Support:** Analyze and diversify across equities, precious metals (gold & silver), commodities, and digital assets.
- **Risk & Performance Analytics:** Automated computation of expected return, annualized volatility, Sharpe ratio, correlation/covariance matrices, and drawdown metrics.
- **Interactive Web Interface:** Designed to make quantitative asset allocation intuitive for non-technical users without sacrificing analytical rigor.

---

## 🗺️ Roadmap

This project is actively transitioning from a working local research prototype to a fully documented, public open-source web release:

- [x] Core Python optimization engine with multi-model portfolio construction
- [x] Multi-asset market data ingestion and preprocessing pipeline
- [x] Local web application prototype
- [ ] Modular code refactoring and full unit test coverage
- [ ] Integration of end-to-end neural network and multi-task learning optimization models
- [ ] Comprehensive backtesting and stress-testing module
- [ ] Public web deployment, contributor guidelines, and interactive documentation

---

## 🚀 Quick Start

### Prerequisites
- Python 3.10 or higher
- `pip` package manager

### Installation

```bash
# Clone the repository
git clone [https://github.com/](https://github.com/)[patrikjane2026]/[open-portfolio-optimizer].git
cd [open-portfolio-optimizer]

# Run the local prototype
python app.py
# Create and activate a virtual environment (recommended)
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
