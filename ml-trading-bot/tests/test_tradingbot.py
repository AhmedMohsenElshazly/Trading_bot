from unittest import TestCase
from src.tradingbot import MLTrader
from datetime import datetime
from unittest.mock import patch, MagicMock

class TestMLTrader(TestCase):

    @patch('src.tradingbot.REST')
    def setUp(self, mock_rest):
        self.trader = MLTrader()
        self.trader.api = mock_rest.return_value
        self.trader.symbol = "SPY"
        self.trader.cash_at_risk = 0.5
        self.trader.last_trade = None

    @patch('src.tradingbot.MLTrader.get_cash')
    @patch('src.tradingbot.MLTrader.get_last_price')
    def test_position_sizing(self, mock_get_last_price, mock_get_cash):
        mock_get_cash.return_value = 10000
        mock_get_last_price.return_value = 100
        cash, last_price, quantity = self.trader.position_sizing()
        self.assertEqual(cash, 10000)
        self.assertEqual(last_price, 100)
        self.assertEqual(quantity, 50)

    @patch('src.tradingbot.MLTrader.get_dates')
    @patch('src.tradingbot.estimate_sentiment')
    def test_get_sentiment(self, mock_estimate_sentiment, mock_get_dates):
        mock_get_dates.return_value = (datetime.now().strftime('%Y-%m-%d'), (datetime.now() - timedelta(days=3)).strftime('%Y-%m-%d'))
        mock_estimate_sentiment.return_value = (0.99, "positive")
        probability, sentiment = self.trader.get_sentiment()
        self.assertEqual(probability, 0.99)
        self.assertEqual(sentiment, "positive")

    @patch('src.tradingbot.MLTrader.position_sizing')
    @patch('src.tradingbot.MLTrader.get_sentiment')
    def test_on_trading_iteration_buy(self, mock_get_sentiment, mock_position_sizing):
        mock_position_sizing.return_value = (10000, 100, 50)
        mock_get_sentiment.return_value = (0.999, "positive")
        self.trader.on_trading_iteration()
        self.assertEqual(self.trader.last_trade, "buy")

    @patch('src.tradingbot.MLTrader.position_sizing')
    @patch('src.tradingbot.MLTrader.get_sentiment')
    def test_on_trading_iteration_sell(self, mock_get_sentiment, mock_position_sizing):
        self.trader.last_trade = "buy"
        mock_position_sizing.return_value = (10000, 100, 50)
        mock_get_sentiment.return_value = (0.999, "negative")
        self.trader.on_trading_iteration()
        self.assertEqual(self.trader.last_trade, "sell")