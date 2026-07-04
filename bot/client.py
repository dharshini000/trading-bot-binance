import logging
import random

def place_order(symbol, side, order_type, quantity, price=None):
    try:
        logging.info(
            f"Request: Symbol={symbol}, Side={side}, Type={order_type}, Quantity={quantity}, Price={price}"
        )

        mock_response = {
            "orderId": random.randint(100000, 999999),
            "symbol": symbol,
            "side": side,
            "type": order_type,
            "status": "FILLED" if order_type == "MARKET" else "NEW",
            "executedQty": quantity,
            "avgPrice": price if price else 108000
        }

        logging.info(f"Response: {mock_response}")

        return mock_response

    except Exception as e:
        logging.error(str(e))
        raise