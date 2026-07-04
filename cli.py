import argparse
from bot.client import place_order
from bot.validators import validate_order
from bot.logging_config import setup_logger

setup_logger()

parser = argparse.ArgumentParser(description="Binance Trading Bot")

parser.add_argument("--symbol", required=True, help="Trading pair like BTCUSDT")
parser.add_argument("--side", required=True, help="BUY or SELL")
parser.add_argument("--type", required=True, help="MARKET or LIMIT")
parser.add_argument("--quantity", required=True, type=float, help="Order quantity")
parser.add_argument("--price", type=float, help="Price required for LIMIT order")

args = parser.parse_args()

try:
    validate_order(
        args.side,
        args.type,
        args.quantity,
        args.price
    )

    response = place_order(
        args.symbol,
        args.side,
        args.type,
        args.quantity,
        args.price
    )

    print("\nORDER SUCCESS")
    print("-------------------")
    print("Order ID:", response.get("orderId"))
    print("Status:", response.get("status"))
    print("Executed Qty:", response.get("executedQty"))
    print("Avg Price:", response.get("avgPrice"))

except Exception as e:
    print("\nORDER FAILED")
    print("Error:", str(e))