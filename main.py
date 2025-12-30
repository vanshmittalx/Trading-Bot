import os
import sys
from dotenv import load_dotenv
from rich.console import Console
from rich.table import Table
from rich.prompt import Prompt, FloatPrompt, Confirm
from bot import BasicBot

# Load environment variables
load_dotenv()

console = Console()

def print_header():
    console.print("[bold cyan]Binance Futures Trading Bot (Testnet)[/bold cyan]", justify="center")
    console.print("=" * 50, justify="center")

def main():
    print_header()

    api_key = os.getenv("BINANCE_API_KEY")
    api_secret = os.getenv("BINANCE_API_SECRET")

    if not api_key or not api_secret or "your_testnet" in api_key:
        console.print("[bold red]Error:[/bold red] API credentials not found or invalid in .env file.")
        console.print("Please copy .env.example to .env and add your Binance Testnet keys.")
        return

    try:
        with console.status("[bold green]Connecting to Binance Testnet...[/bold green]"):
            bot = BasicBot(api_key, api_secret, testnet=True)
        console.print("[bold green]Successfully connected![/bold green]")
    except Exception:
        console.print("[bold red]Connection failed. Check your API keys and internet connection.[/bold red]")
        return

    while True:
        console.print("\n[bold yellow]Main Menu:[/bold yellow]")
        console.print("1. [cyan]Check Balance (USDT)[/cyan]")
        console.print("2. [green]Place Market Order[/green]")
        console.print("3. [blue]Place Limit Order[/blue]")
        console.print("4. [red]Exit[/red]")

        choice = Prompt.ask("Select an option", choices=["1", "2", "3", "4"], default="1")

        if choice == "1":
            balance = bot.get_balance()
            if balance is not None:
                console.print(f"Current USDT Balance: [bold gold1]{balance}[/bold gold1]")

        elif choice == "2":
            symbol = Prompt.ask("Enter Symbol (e.g., BTCUSDT)").upper()
            side = Prompt.ask("Side", choices=["BUY", "SELL"])
            quantity = FloatPrompt.ask("Quantity")
            
            if Confirm.ask(f"Place MARKET {side} for {quantity} {symbol}?"):
                order = bot.place_market_order(symbol, side, quantity)
                if order:
                    console.print(f"[bold green]Order Filled![/bold green] ID: {order['orderId']}")
                    console.print(f"Status: {order['status']}")

        elif choice == "3":
            symbol = Prompt.ask("Enter Symbol (e.g., BTCUSDT)").upper()
            side = Prompt.ask("Side", choices=["BUY", "SELL"])
            quantity = FloatPrompt.ask("Quantity")
            price = FloatPrompt.ask("Price")

            if Confirm.ask(f"Place LIMIT {side} for {quantity} {symbol} at {price}?"):
                order = bot.place_limit_order(symbol, side, quantity, price)
                if order:
                    console.print(f"[bold green]Order Placed![/bold green] ID: {order['orderId']}")
                    console.print(f"Status: {order['status']}")

        elif choice == "4":
            console.print("Exiting...")
            break

if __name__ == "__main__":
    main()
