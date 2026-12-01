"""Core quantitative portfolio optimization engine."""

from typing import Dict
import numpy as np
import pandas as pd
from scipy.optimize import minimize


class PortfolioOptimizer:
    """Constructs optimal portfolios using classical and risk-based methods."""

    def __init__(
        self,
        returns: pd.DataFrame,
        risk_free_rate: float = 0.04,
        periods_per_year: int = 252,
    ) -> None:
        if returns.empty or returns.shape[1] < 2:
            raise ValueError("Returns DataFrame must contain at least 2 assets.")
        self.returns = returns
        self.tickers = list(returns.columns)
        self.n_assets = len(self.tickers)
        self.risk_free_rate = risk_free_rate
        self.periods_per_year = periods_per_year
        self.mean_returns = returns.mean().values * periods_per_year
        self.cov_matrix = returns.cov().values * periods_per_year

    def portfolio_metrics(self, weights: np.ndarray) -> Dict[str, float]:
        """Compute annualized return, volatility, and Sharpe ratio."""
        w = np.asarray(weights, dtype=float)
        expected_return = float(np.dot(w, self.mean_returns))
        volatility = float(np.sqrt(w.T @ self.cov_matrix @ w))
        sharpe = (
            (expected_return - self.risk_free_rate) / volatility
            if volatility > 0
            else 0.0
        )
        return {
            "expected_return": expected_return,
            "volatility": volatility,
            "sharpe_ratio": sharpe,
        }

    def equal_weight(self) -> np.ndarray:
        """Return a 1/N equally weighted portfolio."""
        return np.full(self.n_assets, 1.0 / self.n_assets)

    def min_volatility(self) -> np.ndarray:
        """Markowitz Minimum Volatility portfolio (long-only)."""
        init_w = self.equal_weight()
        bounds = tuple((0.0, 1.0) for _ in range(self.n_assets))
        constraints = {"type": "eq", "fun": lambda w: np.sum(w) - 1.0}

        def objective(w: np.ndarray) -> float:
            return float(np.sqrt(w.T @ self.cov_matrix @ w))

        result = minimize(
            objective, init_w, method="SLSQP", bounds=bounds, constraints=constraints
        )
        return result.x

    def max_sharpe(self) -> np.ndarray:
        """Markowitz Maximum Sharpe Ratio portfolio (long-only)."""
        init_w = self.equal_weight()
        bounds = tuple((0.0, 1.0) for _ in range(self.n_assets))
        constraints = {"type": "eq", "fun": lambda w: np.sum(w) - 1.0}

        def neg_sharpe(w: np.ndarray) -> float:
            metrics = self.portfolio_metrics(w)
            return -metrics["sharpe_ratio"]

        result = minimize(
            neg_sharpe, init_w, method="SLSQP", bounds=bounds, constraints=constraints
        )
        return result.x

    def risk_parity(self) -> np.ndarray:
        """Equal Risk Contribution (Risk Parity) portfolio."""
        init_w = self.equal_weight()
        bounds = tuple((1e-4, 1.0) for _ in range(self.n_assets))
        constraints = {"type": "eq", "fun": lambda w: np.sum(w) - 1.0}
        target = np.full(self.n_assets, 1.0 / self.n_assets)

        def objective(w: np.ndarray) -> float:
            port_var = float(w.T @ self.cov_matrix @ w)
            if port_var <= 0:
                return 1e6
            marginal_contrib = self.cov_matrix @ w
            risk_contrib = (w * marginal_contrib) / port_var
            return float(np.sum((risk_contrib - target) ** 2))

        result = minimize(
            objective, init_w, method="SLSQP", bounds=bounds, constraints=constraints
        )
        return result.x

    def compare_methods(self) -> pd.DataFrame:
        """Run all optimization models and return a comparison summary table."""
        strategies = {
            "Equal Weight": self.equal_weight(),
            "Min Volatility": self.min_volatility(),
            "Max Sharpe": self.max_sharpe(),
            "Risk Parity": self.risk_parity(),
        }
        rows = []
        for name, weights in strategies.items():
            metrics = self.portfolio_metrics(weights)
            row = {"Strategy": name}
            for ticker, weight in zip(self.tickers, weights):
                row[ticker] = round(float(weight), 4)
            row["Return"] = round(metrics["expected_return"], 4)
            row["Volatility"] = round(metrics["volatility"], 4)
            row["Sharpe"] = round(metrics["sharpe_ratio"], 4)
            rows.append(row)
        return pd.DataFrame(rows).set_index("Strategy")
