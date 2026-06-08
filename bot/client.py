import os
from binance.client import Client
import logging

logger = logging.getLogger("trading_bot")

def get_binance_client() -> Client:
    api_key = os.getenv('BINANCE_API_KEY')
    api_secret = os.getenv('BINANCE_API_SECRET')

    if not api_key or not api_secret:
        logger.error("API keys not found. Please set BINANCE_API_KEY and BINANCE_API_SECRET environment variables.")
        raise ValueError("Missing Binance API keys in environment variables.")

    logger.info("Initializing Binance Futures Testnet client...")
    
    # Initialize client and enable testnet
    client = Client(api_key, api_secret, testnet=True)
    return client
