from .client import BinanceFuturesClient
from .logging_config import setup_logger

logger = setup_logger()


class OrderService:
    def __init__(self, client: BinanceFuturesClient):
        self.client = client

    def place_order(self, symbol: str, side: str, order_type: str, quantity: str, price=None):
        payload = {
            "symbol": symbol,
            "side": side,
            "type": order_type,
            "quantity": quantity,
        }

        if order_type == "LIMIT":
            payload["price"] = price
            payload["timeInForce"] = "GTC"

        logger.info("ORDER REQUEST SUMMARY | %s", payload)
        result = self.client.post_signed("/fapi/v1/order", payload)
        logger.info("ORDER PLACED SUCCESSFULLY | orderId=%s", result.get("orderId"))
        return result
