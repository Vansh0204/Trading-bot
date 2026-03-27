import unittest
from unittest.mock import MagicMock
from bot.orders import execute_order

class TestOrderExecution(unittest.TestCase):
    def setUp(self):
        self.mock_client = MagicMock()

    def test_execute_market_order_success(self):
        # Mock successful response
        self.mock_client.futures_create_order.return_value = {
            "orderId": 12345,
            "status": "FILLED",
            "executedQty": "0.001",
            "avgPrice": "60000.0"
        }
        
        result = execute_order(self.mock_client, "BTCUSDT", "BUY", "MARKET", 0.001)
        
        self.assertTrue(result["success"])
        self.assertEqual(result["orderId"], 12345)
        self.mock_client.futures_create_order.assert_called_once_with(
            symbol="BTCUSDT", side="BUY", type="MARKET", quantity=0.001
        )

    def test_execute_limit_order_success(self):
        self.mock_client.futures_create_order.return_value = {
            "orderId": 67890,
            "status": "NEW",
            "executedQty": "0.0",
            "avgPrice": "0.0"
        }
        
        result = execute_order(self.mock_client, "BTCUSDT", "SELL", "LIMIT", 0.001, 65000.0)
        
        self.assertTrue(result["success"])
        self.assertEqual(result["orderId"], 67890)
        self.mock_client.futures_create_order.assert_called_once_with(
            symbol="BTCUSDT", side="SELL", type="LIMIT", quantity=0.001, price=65000.0, timeInForce="GTC"
        )

if __name__ == "__main__":
    unittest.main()
