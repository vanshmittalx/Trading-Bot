from flask import Flask, render_template, request, jsonify
from bot import BasicBot
import os
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
bot_instance = None

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/connect', methods=['POST'])
def connect():
    global bot_instance
    data = request.json
    api_key = data.get('api_key')
    api_secret = data.get('api_secret')
    
    # improved: if no keys provided, try loading from env
    if not api_key:
        api_key = os.getenv("BINANCE_API_KEY")
    if not api_secret:
        api_secret = os.getenv("BINANCE_API_SECRET")

    if not api_key or not api_secret:
        return jsonify({"success": False, "error": "Missing API Keys"}), 400

    try:
        bot_instance = BasicBot(api_key, api_secret, testnet=True)
        return jsonify({"success": True, "message": "Connected to Binance Testnet"})
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500

@app.route('/api/balance', methods=['GET'])
def get_balance():
    global bot_instance
    if not bot_instance:
        return jsonify({"success": False, "error": "Bot not initialized"}), 400
    
    try:
        balance = bot_instance.get_balance()
        return jsonify({"success": True, "balance": balance})
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500

@app.route('/api/order', methods=['POST'])
def place_order():
    global bot_instance
    if not bot_instance:
        return jsonify({"success": False, "error": "Bot not initialized"}), 400

    data = request.json
    symbol = data.get('symbol', 'BTCUSDT').upper()
    side = data.get('side', 'BUY').upper()
    order_type = data.get('type', 'MARKET').upper()
    quantity = float(data.get('quantity', 0))
    price = float(data.get('price', 0))

    try:
        order = None
        if order_type == 'MARKET':
            order = bot_instance.place_market_order(symbol, side, quantity)
        elif order_type == 'LIMIT':
            if price <= 0:
                 return jsonify({"success": False, "error": "Price must be > 0 for Limit orders"}), 400
            order = bot_instance.place_limit_order(symbol, side, quantity, price)
        else:
            return jsonify({"success": False, "error": "Invalid order type"}), 400

        if order:
            return jsonify({"success": True, "order": order})
        else:
            return jsonify({"success": False, "error": "Order placement failed"}), 500

    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500

if __name__ == '__main__':
    print("Starting Flask server on http://localhost:5000")
    app.run(debug=True, port=5000)
