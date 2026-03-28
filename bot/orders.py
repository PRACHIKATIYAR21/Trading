import logging
from .client import get_binance_client
from binance.exceptions import BinanceAPIException, BinanceOrderException
import requests

logger = logging.getLogger('trading_bot.orders')

def place_order(symbol, side, order_type, quantity, price=None, stopPrice=None):
    """
    Place a futures order on Binance Testnet based on specified parameters.
    """
    client = get_binance_client()
    
    logger.info(f"Preparing {order_type} order for {quantity} {symbol} ({side})")
    
    params = {
        'symbol': symbol,
        'side': side,
        'type': order_type,
        'quantity': quantity
    }
    
    if order_type in ['LIMIT', 'STOP_LIMIT'] and price is not None:
        params['price'] = price
        params['timeInForce'] = 'GTC'
    
    if order_type == 'STOP_LIMIT':
        params['type'] = 'STOP'  # python-binance futures usually uses STOP for STOP_LIMIT type
        if stopPrice is not None:
            params['stopPrice'] = stopPrice
            
    logger.debug(f"API Request Parameters: {params}")
    
    try:
        response = client.futures_create_order(**params)
        logger.info(f"API Response: {response}")
        return response
    except BinanceAPIException as e:
        logger.error(f"Binance API Error: [{e.status_code}] {e.message}")
        raise ValueError(f"API Error ({e.status_code}): {e.message}")
    except BinanceOrderException as e:
        logger.error(f"Binance Order Error: {e.message}")
        raise ValueError(f"Order Error: {e.message}")
    except requests.exceptions.RequestException as e:
        logger.error(f"Network Error: {str(e)}")
        raise ValueError("Failed to connect to the Binance API. Check your network connection.")
    except Exception as e:
        logger.exception("Unexpected exception occurred in place_order.")
        raise
