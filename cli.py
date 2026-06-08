import argparse
import sys
from bot.logging_config import setup_logging
from bot.client import get_binance_client
from bot.validators import validate_symbol, validate_side, validate_order_type, validate_quantity, validate_price
from bot.orders import place_market_order, place_limit_order

def main():
    logger = setup_logging()

    parser = argparse.ArgumentParser(description="Binance Futures Testnet Trading Bot")
    parser.add_argument("--symbol", required=True, help="Trading symbol (e.g., BTCUSDT)")
    parser.add_argument("--side", required=True, choices=["BUY", "SELL", "buy", "sell"], help="Order side: BUY or SELL")
    parser.add_argument("--type", required=True, choices=["MARKET", "LIMIT", "market", "limit"], help="Order type: MARKET or LIMIT")
    parser.add_argument("--quantity", required=True, help="Order quantity")
    parser.add_argument("--price", help="Order price (required for LIMIT orders)")

    args = parser.parse_args()

    try:
        # Validation
        symbol = validate_symbol(args.symbol)
        side = validate_side(args.side)
        order_type = validate_order_type(args.type)
        quantity = validate_quantity(args.quantity)
        price = validate_price(args.price, order_type)

        # Initialize Client
        client = get_binance_client()

        # Execute Order
        if order_type == "MARKET":
            response = place_market_order(client, symbol, side, quantity)
        elif order_type == "LIMIT":
            response = place_limit_order(client, symbol, side, quantity, price)

        if not response:
            logger.error("Order placement failed. Check logs for details.")
            sys.exit(1)
        
        logger.info("Application finished successfully.")

    except ValueError as e:
        logger.error(f"Input Validation Error: {e}")
        sys.exit(1)
    except Exception as e:
        logger.error(f"Initialization or Unexpected Error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
