import argparse
import sys
from pprint import pprint

from bot.client import BinanceFuturesClient
from bot.orders import OrderService
from bot.validators import validate_order_input
from bot.logging_config import setup_logger

logger = setup_logger()


def build_parser():
    parser = argparse.ArgumentParser(
        description="Simplified Binance Futures Testnet Trading Bot"
    )
    parser.add_argument("--symbol", required=True, help="Trading pair, example BTCUSDT")
    parser.add_argument("--side", required=True, help="BUY or SELL")
    parser.add_argument("--type", required=True, help="MARKET or LIMIT")
    parser.add_argument("--quantity", required=True, help="Order quantity, example 0.001")
    parser.add_argument("--price", required=False, help="Required only for LIMIT orders")
    return parser


def print_summary(data):
    print("\n========== ORDER REQUEST SUMMARY ==========")
    print(f"Symbol     : {data['symbol']}")
    print(f"Side       : {data['side']}")
    print(f"Order Type : {data['order_type']}")
    print(f"Quantity   : {data['quantity']}")
    if data.get("price"):
        print(f"Price      : {data['price']}")


def print_response(response):
    print("\n========== ORDER RESPONSE DETAILS ==========")
    print(f"Order ID      : {response.get('orderId')}")
    print(f"Status        : {response.get('status')}")
    print(f"Executed Qty  : {response.get('executedQty')}")
    print(f"Average Price : {response.get('avgPrice') or response.get('avg_price') or 'N/A'}")
    print("\nFull response:")
    pprint(response)


def main():
    parser = build_parser()
    args = parser.parse_args()

    try:
        order_data = validate_order_input(
            symbol=args.symbol,
            side=args.side,
            order_type=args.type,
            quantity=args.quantity,
            price=args.price,
        )
        print_summary(order_data)

        client = BinanceFuturesClient()
        order_service = OrderService(client)
        response = order_service.place_order(
            symbol=order_data["symbol"],
            side=order_data["side"],
            order_type=order_data["order_type"],
            quantity=order_data["quantity"],
            price=order_data.get("price"),
        )

        print_response(response)
        print("\n✅ Order placed successfully on Binance Futures Testnet")

    except Exception as exc:
        logger.exception("APPLICATION ERROR | %s", exc)
        print(f"\n❌ Failed: {exc}")
        sys.exit(1)


if __name__ == "__main__":
    main()
