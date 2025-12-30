import logging
from binance.client import Client
from binance.exceptions import BinanceAPIException

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler("bot.log"),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

class BasicBot:
    def __init__(self, api_key, api_secret, testnet=True):
        """
        Initialize the Binance Bot.
        
        Args:
            api_key (str): Binance API Key
            api_secret (str): Binance API Secret
            testnet (bool): Whether to use Testnet or Mainnet (default: True)
        """
        try:
            self.client = Client(api_key, api_secret, testnet=testnet)
            logger.info(f"Bot initialized in {'Testnet' if testnet else 'Mainnet'} mode.")
            # Ping to verify connection
            self.client.ping()
            logger.info("Connection to Binance API successful.")
        except Exception as e:
            logger.error(f"Failed to initialize bot: {e}")
            raise

    def get_balance(self, asset='USDT'):
        """
        Get the balance of a specific asset in Futures account.
        
        Args:
            asset (str): The asset symbol (default: 'USDT')
            
        Returns:
            float: The available balance or None if not found/error.
        """
        try:
            account_info = self.client.futures_account()
            for balance in account_info['assets']:
                if balance['asset'] == asset:
                    available = float(balance['availableBalance'])
                    logger.info(f"Balance for {asset}: {available}")
                    return available
            logger.warning(f"Asset {asset} not found in account.")
            return 0.0
        except BinanceAPIException as e:
            logger.error(f"Error fetching balance: {e}")
            return None
        except Exception as e:
            logger.error(f"Unexpected error fetching balance: {e}")
            return None

    def place_market_order(self, symbol, side, quantity):
        """
        Place a Market Order.
        
        Args:
            symbol (str): Trading pair, e.g., 'BTCUSDT'
            side (str): 'BUY' or 'SELL'
            quantity (float): Amount to trade
            
        Returns:
            dict: Order response or None if failed.
        """
        try:
            logger.info(f"Attempting Market {side} order for {quantity} {symbol}...")
            order = self.client.futures_create_order(
                symbol=symbol,
                side=side.upper(),
                type='MARKET',
                quantity=quantity
            )
            logger.info(f"Market order placed successfully: {order['orderId']}")
            return order
        except BinanceAPIException as e:
            logger.error(f"Binance API Error placing market order: {e}")
            return None
        except Exception as e:
            logger.error(f"Unexpected error placing market order: {e}")
            return None

    def place_limit_order(self, symbol, side, quantity, price):
        """
        Place a Limit Order.
        
        Args:
            symbol (str): Trading pair, e.g., 'BTCUSDT'
            side (str): 'BUY' or 'SELL'
            quantity (float): Amount to trade
            price (float): Limit price
            
        Returns:
            dict: Order response or None if failed.
        """
        try:
            logger.info(f"Attempting Limit {side} order for {quantity} {symbol} at {price}...")
            order = self.client.futures_create_order(
                symbol=symbol,
                side=side.upper(),
                type='LIMIT',
                timeInForce='GTC',  # Good Till Cancel
                quantity=quantity,
                price=price
            )
            logger.info(f"Limit order placed successfully: {order['orderId']}")
            return order
        except BinanceAPIException as e:
            logger.error(f"Binance API Error placing limit order: {e}")
            return None
        except Exception as e:
            logger.error(f"Unexpected error placing limit order: {e}")
            return None
