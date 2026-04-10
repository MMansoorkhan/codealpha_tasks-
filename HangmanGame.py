import csv
from datetime import datetime

# Hardcoded stock prices (simulating real-time data)
STOCK_PRICES = {
    "AAPL": 180.50,
    "TSLA": 250.75,
    "GOOGL": 142.30,
    "MSFT": 380.20,
    "AMZN": 185.90
}


def display_available_stocks():
    print("\n📈 Available Stocks:")
    for symbol, price in STOCK_PRICES.items():
        print(f"  {symbol}: ${price:.2f}")


def get_portfolio():
    portfolio = []

    print("\n💼 Build Your Portfolio (enter 'done' to finish)")

    while True:
        stock = input("\nEnter stock symbol (or 'done'): ").upper().strip()

        if stock == "DONE":
            break

        if stock not in STOCK_PRICES:
            print(f"❌ '{stock}' not available. Choose from: {', '.join(STOCK_PRICES.keys())}")
            continue

        try:
            quantity = int(input(f"Enter quantity of {stock}: "))
            if quantity <= 0:
                print("Quantity must be positive.")
                continue
        except ValueError:
            print("Please enter a valid number.")
            continue

        portfolio.append({"symbol": stock, "quantity": quantity})
        print(f"✅ Added {quantity} shares of {stock}")

    return portfolio


def calculate_portfolio(portfolio):
    total_value = 0
    breakdown = []

    print("\n" + "=" * 50)
    print("📊 PORTFOLIO SUMMARY")
    print("=" * 50)

    for item in portfolio:
        symbol = item["symbol"]
        quantity = item["quantity"]
        price = STOCK_PRICES[symbol]
        value = quantity * price
        total_value += value

        breakdown.append({
            "symbol": symbol,
            "quantity": quantity,
            "price": price,
            "value": value
        })

        print(f"{symbol:6} | {quantity:4} shares × ${price:8.2f} = ${value:10.2f}")

    print("-" * 50)
    print(f"💰 TOTAL INVESTMENT VALUE: ${total_value:,.2f}")
    print("=" * 50)

    return breakdown, total_value


def save_to_csv(breakdown, total_value):
    filename = f"portfolio_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"

    with open(filename, 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(["Symbol", "Quantity", "Price", "Value"])

        for item in breakdown:
            writer.writerow([
                item["symbol"],
                item["quantity"],
                item["price"],
                item["value"]
            ])

        writer.writerow(["TOTAL", "", "", total_value])

    print(f"\n💾 Portfolio saved to: {filename}")


def main():
    print("🚀 Stock Portfolio Tracker")
    display_available_stocks()

    portfolio = get_portfolio()

    if not portfolio:
        print("No stocks added. Exiting.")
        return

    breakdown, total_value = calculate_portfolio(portfolio)

    save_option = input("\nSave to CSV? (y/n): ").lower()
    if save_option == 'y':
        save_to_csv(breakdown, total_value)


if __name__ == "__main__":
    main()