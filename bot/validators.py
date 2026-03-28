def validate_cli_input(args):
    """
    Validate the parsed CLI arguments to ensure required parameters are valid
    and available for the specific order type.
    """
    errors = []
    
    if not args.symbol or str(args.symbol).strip() == "":
        errors.append("Symbol cannot be empty.")
        
    if args.side not in ['BUY', 'SELL']:
        errors.append("Side must be BUY or SELL.")
        
    if args.type not in ['MARKET', 'LIMIT', 'STOP_LIMIT']:
        errors.append("Order type must be MARKET, LIMIT, or STOP_LIMIT.")
        
    if args.quantity is None or args.quantity <= 0:
        errors.append("Quantity must be a positive number.")
        
    if args.type in ['LIMIT', 'STOP_LIMIT'] and args.price is None:
        errors.append(f"Price is required for {args.type} orders.")
        
    if args.type == 'STOP_LIMIT' and args.stopPrice is None:
        errors.append("StopPrice is required for STOP_LIMIT orders.")
        
    return errors
