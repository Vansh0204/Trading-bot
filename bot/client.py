import os
import logging
import time
from binance.client import Client
from binance.exceptions import BinanceAPIException, BinanceRequestException
from dotenv import load_dotenv

logger = logging.getLogger(__name__)

class BinanceClient:
    def __init__(self):
        load_dotenv()
        api_key = os.getenv("BINANCE_API_KEY")
        api_secret = os.getenv("BINANCE_API_SECRET")
        
        if not api_key or not api_secret:
            logger.error("API Key or Secret missing in .env file.")
            raise ValueError("BINANCE_API_KEY and BINANCE_API_SECRET must be set in .env")

        self.api_key = str(api_key).strip()
        self.api_secret = str(api_secret).strip()

        try:
            # Initialize client
            self.client = Client(self.api_key, self.api_secret, testnet=True)
            
            # Explicitly set the Futures Testnet URL (sometimes needed in certain versions)
            self.client.FUTURES_URL = 'https://testnet.binancefuture.com/fapi'
            
            # Robust time synchronization
            server_time = self.client.get_server_time()
            local_time = int(time.time() * 1000)
            self.client.timestamp_offset = server_time['serverTime'] - local_time
            logger.info(f"Time synchronized. Offset: {self.client.timestamp_offset}ms")
            
            # Verify connectivity
            self.client.futures_account_balance(recvWindow=60000)
            logger.info("Successfully connected to Binance Futures Testnet.")
        except (BinanceAPIException, BinanceRequestException) as e:
            logger.error(f"Failed to connect to Binance API: {e}")
            raise

    def get_client(self):
        return self.client
