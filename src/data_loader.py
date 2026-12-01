"""Market data loading and preprocessing utilities."""

from typing import List
import numpy as np
import pandas as pd
import yfinance as yf


def fetch_price_data(tickers: List[str], period: str = "2y") -> pd.DataFrame:
    """Download adjusted closing prices for a list of tickers via Yahoo Finance."""
    raw = yf.download(tickers, period=period, auto_adjust=True, progress=False)
    if raw is None or raw.empty:
        raise ValueError("No market data returned from Yahoo Finance.")

    if isinstance(raw.columns, pd.MultiIndex):
        prices = raw["Close"]
    elif "Close" in raw.columns:
        prices = raw[["Close"]]
        prices.columns = tickers[:1]
    else:
        prices = raw

    if isinstance(prices, pd.Series):
        prices = prices.to_frame(name=tickers[0])

    prices = prices.dropna(how="all").ffill().dropna()
    return prices


def generate_sample_data(
    tickers: List[str], n_days: int = 504, seed: int = 42
) -> pd.DataFrame:
    """Generate synthetic daily prices for offline testing and reproducibility."""
    rng = np.random.default_rng(seed)
    dates = pd.bdate_range(end=pd.Timestamp.today().normalize(), periods=n_days)
    data = {}
    for idx, ticker in enumerate(tickers):
        drift = 0.0003 + idx * 0.00005
        vol = 0.01 + (idx % 3) * 0.004
        daily_returns = rng.normal(loc=drift, scale=vol, size=n_days)
        data[ticker] = 100.0 * np.cumprod(1.0 + daily_returns)
    return pd.DataFrame(data, index=dates)


def compute_returns(prices: pd.DataFrame) -> pd.DataFrame:
    """Calculate simple daily percentage returns."""
    return prices.pct_change().dropna()
