import argparse
import sys
from bot.logging_config import setup_logger
from bot.validators import validate_cli_input
from bot.orders import place_order

def main():
    logger = setup_logger()
    
    parser = argparse.ArgumentParser(description="Binance Futures Testnet Trading Bot")
    parser.add_argument('--symbol', type=str, required=True, help="Trading pair symbol (e.g., BTCUSDT)")
    parser.add_argument('--side', type=str, required=True, choices=['BUY', 'SELL'], help="BUY or SELL")
    parser.add_argument('--type', type=str, required=True, choices=['MARKET', 'LIMIT', 'STOP_LIMIT'], help="Order type: MARKET, LIMIT, STOP_LIMIT")
    parser.add_argument('--quantity', type=float, required=True, help="Quantity to trade")
    parser.add_argument('--price', type=float, help="Order price (required for LIMIT and STOP_LIMIT)")
    parser.add_argument('--stopPrice', type=float, help="Stop price (required for STOP_LIMIT)")
    
    args = parser.parse_args()
    
    # Validation phase
    errors = validate_cli_input(args)
    if errors:
        for err in errors:
            logger.error(f"Validation Error: {err}")
            print(f"Error: {err}")
        sys.exit(1)
        
    # Standard Output requirement before request
    print("="*40)
    print("ORDER REQUEST SUMMARY")
    print(f"Symbol:     {args.symbol}")
    print(f"Side:       {args.side}")
    print(f"Type:       {args.type}")
    print(f"Quantity:   {args.quantity}")
    if args.price is not None:
        print(f"Price:      {args.price}")
    if args.stopPrice is not None:
        print(f"Stop Price: {args.stopPrice}")
    print("="*40)
    
    # Execution phase
    try:
        response = place_order(
            symbol=args.symbol,
            side=args.side,
            order_type=args.type,
            quantity=args.quantity,
            price=args.price,
            stopPrice=args.stopPrice
        )
        # Standard Output requirement after request
        print("\nSUCCESS: Order Placed Successfully!")
        print(f"Order ID:     {response.get('orderId')}")
        print(f"Status:       {response.get('status')}")
        print(f"Executed Qty: {response.get('executedQty')}")
        if 'avgPrice' in response and float(response['avgPrice']) > 0:
            print(f"Avg Price:    {response.get('avgPrice')}")
            
    except ValueError as e:
        print("\nFAILURE: Could not place order.")
        print(f"Reason: {str(e)}")
        sys.exit(1)
    except Exception as e:
        logger.exception("A critical error occurred while attempting to place order.")
        print("\nFAILURE: An unexpected error occurred.")
        print("Please check logs/bot.log for detailed stack traces.")
        sys.exit(1)

if __name__ == "__main__":
    main()
