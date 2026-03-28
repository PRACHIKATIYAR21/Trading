import os
import logging
from binance.client import Client

logger = logging.getLogger('trading_bot.client')

def get_binance_client():
    """
    Initialize and return the Binance API client using the environment variables.
    Connecting to Binance Futures Testnet automatically if testnet=True.
    """
    api_key = os.environ.get('BINANCE_API_KEY')
    api_secret = os.environ.get('BINANCE_API_SECRET')
    
    if not api_key or not api_secret:
        logger.error("API credentials missing. Please set BINANCE_API_KEY and BINANCE_API_SECRET.")
        raise ValueError("BINANCE_API_KEY and BINANCE_API_SECRET must be set in environment variables")
        
    # testnet=True ensures the client points to the Binance testnet endpoint
    client = Client(api_key, api_secret, testnet=True)
    return client
