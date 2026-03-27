import logging
from binance.exceptions import BinanceAPIException, BinanceRequestException

logger = logging.getLogger(__name__)

def execute_order(client, symbol, side, order_type, quantity, price=None):
    """
    Executes an order on Binance Futures Testnet.
    """
    try:
        params = {
            "symbol": symbol,
            "side": side,
            "type": order_type,
            "quantity": quantity,
            "recvWindow": 60000, # Increased window to 60 seconds for robustness
        }
        
        if order_type == "LIMIT":
            params["price"] = price
            params["timeInForce"] = "GTC"  # Good Till Cancelled is standard for Limit orders

        logger.info(f"Placing {order_type} {side} order for {quantity} {symbol}...")
        
        response = client.futures_create_order(**params)
        
        logger.info(f"Order placed successfully. OrderID: {response.get('orderId')}")
        logger.debug(f"API Response: {response}")
        
        return {
            "success": True,
            "orderId": response.get("orderId"),
            "status": response.get("status"),
            "executedQty": response.get("executedQty"),
            "avgPrice": response.get("avgPrice", "0.0"),
            "full_response": response
        }

    except (BinanceAPIException, BinanceRequestException) as e:
        logger.error(f"API Error occurred: {e}")
        return {
            "success": False,
            "error": str(e)
        }
    except Exception as e:
        logger.error(f"An unexpected error occurred: {e}")
        return {
            "success": False,
            "error": "Internal Error"
        }
