import csv
import os
from datetime import datetime

# ─── Hardcoded Stock Prices (USD) ─────────────────────────────
STOCK_PRICES = {
    "AAPL":  182.50,
    "TSLA":  248.00,
    "GOOGL": 175.30,
    "AMZN":  195.80,
    "MSFT":  420.00,
    "META":  510.00,
    "NVDA":  875.00,
}

def display_available_stocks():
    print("\n📊 Available Stocks:")
    print("─" * 30)
    print(f"{'Symbol':<10} {'Price (USD)':>12}")
    print("─" * 30)
    for symbol, price in STOCK_PRICES.items():
        print(f"{symbol:<10} ${price:>11.2f}")
    print("─" * 30)

def get_portfolio():
    portfolio = {}
    print("\n🗂️  Enter your stock holdings (type 'done' to finish):")

    while True:
        symbol = input("\nStock symbol (e.g., AAPL): ").upper().strip()

        if symbol == "DONE":
            break

        if symbol not in STOCK_PRICES:
            print(f"⚠️  '{symbol}' not found! Available: {', '.join(STOCK_PRICES.keys())}")
            continue

        try:
            qty = int(input(f"Quantity of {symbol}: "))
            if qty <= 0:
                print("⚠️  Quantity must be a positive number!")
                continue
        except ValueError:
            print("⚠️  Please enter a valid number!")
            continue

        if symbol in portfolio:
            portfolio[symbol] += qty
        else:
            portfolio[symbol] = qty

        print(f"✅ Added {qty} shares of {symbol}")

    return portfolio

def display_portfolio(portfolio):
    if not portfolio:
        print("\n⚠️  Portfolio is empty!")
        return

    total = 0
    print("\n" + "═" * 55)
    print("         📈  YOUR STOCK PORTFOLIO SUMMARY")
    print("═" * 55)
    print(f"{'Symbol':<10} {'Qty':>6} {'Price':>12} {'Value':>14}")
    print("─" * 55)

    rows = []
    for symbol, qty in portfolio.items():
        price = STOCK_PRICES[symbol]
        value = qty * price
        total += value
        rows.append((symbol, qty, price, value))
        print(f"{symbol:<10} {qty:>6} ${price:>11.2f} ${value:>13.2f}")

    print("─" * 55)
    print(f"{'TOTAL PORTFOLIO VALUE':>40}  ${total:>13.2f}")
    print("═" * 55)

    return rows, total

def save_to_file(portfolio_rows, total):
    choice = input("\n💾 Save portfolio? (csv / txt / no): ").lower().strip()

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

    if choice == "csv":
        filename = f"portfolio_{timestamp}.csv"
        with open(filename, "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["Symbol", "Quantity", "Price (USD)", "Value (USD)"])
            for row in portfolio_rows:
                writer.writerow([row[0], row[1], f"{row[2]:.2f}", f"{row[3]:.2f}"])
            writer.writerow([])
            writer.writerow(["Total", "", "", f"{total:.2f}"])
        print(f"✅ Saved to '{filename}'")

    elif choice == "txt":
        filename = f"portfolio_{timestamp}.txt"
        with open(filename, "w") as f:
            f.write("STOCK PORTFOLIO SUMMARY\n")
            f.write("=" * 45 + "\n")
            f.write(f"{'Symbol':<10} {'Qty':>6} {'Price':>10} {'Value':>12}\n")
            f.write("-" * 45 + "\n")
            for row in portfolio_rows:
                f.write(f"{row[0]:<10} {row[1]:>6} ${row[2]:>9.2f} ${row[3]:>11.2f}\n")
            f.write("-" * 45 + "\n")
            f.write(f"{'TOTAL':<10} {'':>6} {'':>10} ${total:>11.2f}\n")
            f.write(f"\nGenerated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        print(f"✅ Saved to '{filename}'")

    else:
        print("📁 Portfolio not saved.")

def main():
    print("╔══════════════════════════════════╗")
    print("║   📊 STOCK PORTFOLIO TRACKER     ║")
    print("╚══════════════════════════════════╝")

    display_available_stocks()
    portfolio = get_portfolio()

    if portfolio:
        result = display_portfolio(portfolio)
        if result:
            rows, total = result
            save_to_file(rows, total)

    print("\n👋 Thank you for using Stock Portfolio Tracker!")

if __name__ == "__main__":
    main()
