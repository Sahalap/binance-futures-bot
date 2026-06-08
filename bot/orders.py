import logging
from binance.client import Client
from binance.exceptions import BinanceAPIException, BinanceRequestException

logger = logging.getLogger("trading_bot")

def place_market_order(client: Client, symbol: str, side: str, quantity: float):
    logger.info(f"Requesting MARKET {side} order for {quantity} {symbol}")
    try:
        response = client.futures_create_order(
            symbol=symbol,
            side=side,
            type='MARKET',
            quantity=quantity
        )
        _log_order_success(response)
        return response
    except BinanceAPIException as e:
        logger.error(f"Binance API Exception occurred: {e}")
    except BinanceRequestException as e:
        logger.error(f"Binance Request Exception occurred: {e}")
    except Exception as e:
        logger.error(f"An unexpected error occurred: {e}")
    return None

def place_limit_order(client: Client, symbol: str, side: str, quantity: float, price: float):
    logger.info(f"Requesting LIMIT {side} order for {quantity} {symbol} at price {price}")
    try:
        response = client.futures_create_order(
            symbol=symbol,
            side=side,
            type='LIMIT',
            timeInForce='GTC',
            quantity=quantity,
            price=str(price)
        )
        _log_order_success(response)
        return response
    except BinanceAPIException as e:
        logger.error(f"Binance API Exception occurred: {e}")
    except BinanceRequestException as e:
        logger.error(f"Binance Request Exception occurred: {e}")
    except Exception as e:
        logger.error(f"An unexpected error occurred: {e}")
    return None

def _log_order_success(response: dict):
    logger.info("Order successfully placed!")
    order_id = response.get('orderId')
    status = response.get('status')
    executed_qty = response.get('executedQty')
    avg_price = response.get('avgPrice')
    
    details = f"Details - OrderId: {order_id}, Status: {status}, Executed Qty: {executed_qty}"
    if avg_price and float(avg_price) > 0:
         details += f", Avg Price: {avg_price}"
    logger.info(details)
