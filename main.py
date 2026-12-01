"""CLI entry point for Open Portfolio Optimizer prototype."""

from src.data_loader import compute_returns, fetch_price_data, generate_sample_data
from src.optimizer import PortfolioOptimizer


def main() -> None:
    tickers = ["SPY", "QQQ", "GLD", "SLV", "BTC-USD"]
    print(f"Fetching market data for: {', '.join(tickers)}...")

    try:
        prices = fetch_price_data(tickers, period="2y")
    except Exception as exc:
        print(f"Live fetch failed ({exc}). Falling back to synthetic sample data.")
        prices = generate_sample_data(tickers)

    returns = compute_returns(prices)
    optimizer = PortfolioOptimizer(returns, risk_free_rate=0.04)
    summary = optimizer.compare_methods()

    print("\n=== Portfolio Optimization Comparison ===")
    print(summary.to_string())


if __name__ == "__main__":
    main()
