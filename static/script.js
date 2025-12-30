// State
let currentOrderType = 'MARKET';

// Elements
const authSection = document.getElementById('auth-section');
const dashboard = document.getElementById('dashboard');
const statusIndicator = document.getElementById('connection-status');
const balanceAmount = document.getElementById('balance-amount');
const logContainer = document.getElementById('activity-log');
const priceGroup = document.getElementById('price-group');
const tabBtns = document.querySelectorAll('.tab-btn');

// Utils
function log(message, type = 'info') {
    const entry = document.createElement('div');
    entry.className = `log-entry ${type}`;
    const time = new Date().toLocaleTimeString();
    entry.textContent = `[${time}] ${message}`;
    logContainer.prepend(entry);
}

// Event Listeners
document.getElementById('connect-btn').addEventListener('click', async () => {
    const apiKey = document.getElementById('api-key').value;
    const apiSecret = document.getElementById('api-secret').value;
    const btn = document.getElementById('connect-btn');
    
    // Allow empty keys to try using .env
    
    btn.disabled = true;
    btn.textContent = 'Connecting...';

    try {
        const res = await fetch('/api/connect', {
            method: 'POST',
            headers: {'Content-Type': 'application/json'},
            body: JSON.stringify({ api_key: apiKey, api_secret: apiSecret })
        });
        const data = await res.json();

        if (res.ok) {
            log(data.message, 'success');
            statusIndicator.textContent = 'Connected';
            statusIndicator.classList.add('connected');
            authSection.classList.add('hidden');
            dashboard.classList.remove('hidden');
            fetchBalance();
        } else {
            log(`Connection failed: ${data.error}`, 'error');
        }
    } catch (e) {
        log(`Network error: ${e.message}`, 'error');
    } finally {
        btn.disabled = false;
        btn.textContent = 'Connect';
    }
});

document.getElementById('refresh-balance-btn').addEventListener('click', fetchBalance);

async function fetchBalance() {
    try {
        const res = await fetch('/api/balance');
        const data = await res.json();
        
        if (res.ok) {
            balanceAmount.textContent = parseFloat(data.balance).toFixed(2);
            log(`Balance updated: ${data.balance} USDT`, 'system');
        } else {
            log(`Failed to fetch balance: ${data.error}`, 'error');
        }
    } catch (e) {
        log(`Error fetching balance: ${e.message}`, 'error');
    }
}

// Tab Switching
tabBtns.forEach(btn => {
    btn.addEventListener('click', () => {
        tabBtns.forEach(b => b.classList.remove('active'));
        btn.classList.add('active');
        currentOrderType = btn.dataset.tab.toUpperCase();
        
        if (currentOrderType === 'LIMIT') {
            priceGroup.style.display = 'block';
        } else {
            priceGroup.style.display = 'none';
        }
    });
});

// Place Order
document.getElementById('order-form').addEventListener('submit', async (e) => {
    e.preventDefault();
    const btn = document.getElementById('place-order-btn');
    btn.disabled = true;

    const symbol = document.getElementById('symbol').value;
    const side = document.getElementById('side').value;
    const quantity = document.getElementById('quantity').value;
    const price = document.getElementById('price').value;

    const payload = {
        symbol,
        side,
        type: currentOrderType,
        quantity: parseFloat(quantity),
        price: currentOrderType === 'LIMIT' ? parseFloat(price) : 0
    };

    try {
        const res = await fetch('/api/order', {
            method: 'POST',
            headers: {'Content-Type': 'application/json'},
            body: JSON.stringify(payload)
        });
        const data = await res.json();

        if (res.ok) {
            log(`Order Successful! ID: ${data.order.orderId}`, 'success');
            fetchBalance(); // refresh balance after order
        } else {
            log(`Order Failed: ${data.error}`, 'error');
        }
    } catch (e) {
        log(`Order Error: ${e.message}`, 'error');
    } finally {
        btn.disabled = false;
    }
});
