import click
import logging
from bot.logging_config import setup_logging
from bot.client import BinanceClient
from bot.validators import (
    validate_symbol, 
    validate_side, 
    validate_order_type, 
    validate_quantity, 
    validate_price
)
from bot.orders import execute_order

# Initialize logging
setup_logging()
logger = logging.getLogger(__name__)

@click.command()
@click.option('--symbol', prompt='Symbol (e.g., BTCUSDT)', help='The trading pair symbol.')
@click.option('--side', prompt='Side (BUY/SELL)', help='Order side.')
@click.option('--type', 'order_type', prompt='Order Type (MARKET/LIMIT)', help='Type of order.')
@click.option('--quantity', prompt='Quantity', help='Amount to trade.')
@click.option('--price', help='Price (required for LIMIT orders).', default=None)
def place_order(symbol, side, order_type, quantity, price):
    """
    Simplified Trading Bot for Binance Futures Testnet.
    Places Market or Limit orders based on user input.
    """
    try:
        # Validate inputs
        symbol = validate_symbol(symbol)
        side = validate_side(side)
        order_type = validate_order_type(order_type)
        quantity = validate_quantity(quantity)
        price = validate_price(price, order_type)

        click.echo("\n--- Order Request Summary ---")
        click.echo(f"Symbol:   {symbol}")
        click.echo(f"Side:     {side}")
        click.echo(f"Type:     {order_type}")
        click.echo(f"Quantity: {quantity}")
        if price:
            click.echo(f"Price:    {price}")
        click.echo("-----------------------------\n")

        # Initialize Binance Client
        bot_client = BinanceClient()
        client = bot_client.get_client()

        # Execute Order
        result = execute_order(client, symbol, side, order_type, quantity, price)

        if result["success"]:
            click.secho("Order Placed Successfully!", fg="green", bold=True)
            click.echo(f"Order ID:      {result['orderId']}")
            click.echo(f"Status:        {result['status']}")
            click.echo(f"Executed Qty:  {result['executedQty']}")
            click.echo(f"Avg Price:     {result['avgPrice']}")
        else:
            click.secho(f"Order Failed: {result['error']}", fg="red", bold=True)

    except ValueError as ve:
        click.secho(f"Input Validation Error: {ve}", fg="yellow")
    except Exception as e:
        click.secho(f"An unexpected error occurred: {e}", fg="red")

if __name__ == '__main__':
    place_order()
