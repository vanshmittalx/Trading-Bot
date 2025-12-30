# Binance Futures Trading Bot (Testnet)

A simplified Python-based trading bot for the Binance Futures Testnet. This project provides both a Command Line Interface (CLI) and a modern Web GUI for interacting with the exchange.

## Features

-   **Dual Interface**:
    -   **Web GUI**: A premium, dark-mode dashboard built with Flask, HTML5, and CSS3.
    -   **CLI**: A rich text command-line tool for quick interactions.
-   **Core Trading**: Place Market and Limit orders (Buy/Sell).
-   **Real-time info**: Fetch account balance (USDT) and view system logs.
-   **Security**: API keys are loaded securely from `.env` or input temporarily in the UI.
-   **Testnet Safe**: Configured strictly for `testnet.binancefuture.com` to prevent real fund loss.

## Prerequisites

-   Python 3.8 or higher.
-   A Binance Futures Testnet Account ([Register/Login here](https://testnet.binancefuture.com/)).

## Installation

1.  **Clone/Download the repository**.
2.  **Install Dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

## Configuration

1.  Create a `.env` file in the root directory (you can copy `.env.example`):
    ```bash
    # Windows
    copy .env.example .env
    ```
2.  Add your API credentials to `.env`:
    ```ini
    BINANCE_API_KEY=your_testnet_api_key_here
    BINANCE_API_SECRET=your_testnet_api_secret_here
    ```

## Usage

### Web GUI (Recommended)

1.  Start the Flask server:
    ```bash
    python server.py
    ```
2.  Open your browser and navigate to **[http://localhost:5000](http://localhost:5000)**.
3.  If you haven't set keys in `.env`, enter them in the "API Configuration" section.
4.  Use the dashboard to monitor balance and place orders.

### Command Line Interface

1.  Run the CLI tool:
    ```bash
    python main.py
    ```
2.  Follow the interactive menu to check balances or trade.

## Project Structure

-   `bot.py`: Core logic class (`BasicBot`) handling API interactions.
-   `server.py`: Flask backend for the Web GUI.
-   `main.py`: Entry point for the CLI tool.
-   `templates/index.html`: Main dashboard HTML.
-   `static/`: CSS and JavaScript files.
-   `requirements.txt`: Python dependencies.

## Disclaimer

This software is for **educational purposes only**. Use strictly on the **Binance Testnet**. The authors are not responsible for any financial losses incurred.
