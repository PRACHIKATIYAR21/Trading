import logging
import os

def setup_logger():
    """
    Configures and returns a logger for the bot that outputs to logs/bot.log
    """
    # Create logs/ directory if it doesn't exist at the project root
    log_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'logs')
    os.makedirs(log_dir, exist_ok=True)
    log_file = os.path.join(log_dir, 'bot.log')
    
    logger = logging.getLogger('trading_bot')
    logger.setLevel(logging.DEBUG)
    
    # Only add handlers if they haven't been added yet
    if not logger.handlers:
        fh = logging.FileHandler(log_file)
        fh.setLevel(logging.DEBUG)
        
        formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
        fh.setFormatter(formatter)
        
        logger.addHandler(fh)
        
    return logger
