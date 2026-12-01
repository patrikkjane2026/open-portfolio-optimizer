"""Unit tests for the portfolio optimization engine."""

import unittest
import numpy as np
from src.data_loader import compute_returns, generate_sample_data
from src.optimizer import PortfolioOptimizer


class TestPortfolioOptimizer(unittest.TestCase):
    def setUp(self) -> None:
        tickers = ["ASSET_A", "ASSET_B", "ASSET_C", "ASSET_D"]
        prices = generate_sample_data(tickers, n_days=300, seed=123)
        returns = compute_returns(prices)
        self.optimizer = PortfolioOptimizer(returns, risk_free_rate=0.03)

    def test_weights_sum_to_one(self) -> None:
        for method in [
            self.optimizer.equal_weight,
            self.optimizer.min_volatility,
            self.optimizer.max_sharpe,
            self.optimizer.risk_parity,
        ]:
            weights = method()
            self.assertAlmostEqual(float(np.sum(weights)), 1.0, places=5)
            self.assertTrue(np.all(weights >= -1e-6))

    def test_min_volatility_beats_equal_weight(self) -> None:
        eq_vol = self.optimizer.portfolio_metrics(self.optimizer.equal_weight())[
            "volatility"
        ]
        min_vol = self.optimizer.portfolio_metrics(self.optimizer.min_volatility())[
            "volatility"
        ]
        self.assertLessEqual(min_vol, eq_vol + 1e-5)


if __name__ == "__main__":
    unittest.main()
