# Stock Portfolio Tracker (CodeAlpha - Task 2)
import csv

# fixed prices in dollars, not live market data
prices = {"AAPL": 180, "TSLA": 250, "GOOGL": 140, "MSFT": 410, "AMZN": 175}


def read_stocks():
    stocks = {}
    while True:
        name = input("\nStock name (type done to stop): ").strip().upper()
        if name == "DONE":
            break
        if name not in prices:
            print("I don't have that one. Try:", ", ".join(prices))
            continue

        try:
            qty = int(input("How many shares? "))
        except ValueError:
            print("Please enter a whole number.")
            continue
        if qty <= 0:
            print("It has to be more than 0.")
            continue

        # same stock entered twice gets added up
        stocks[name] = stocks.get(name, 0) + qty
    return stocks


def total_value(stocks):
    total = 0
    for name, qty in stocks.items():
        total += prices[name] * qty
    return total


def save_report(stocks):
    with open("portfolio.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["Stock", "Quantity", "Price", "Value"])
        for name, qty in stocks.items():
            writer.writerow([name, qty, prices[name], prices[name] * qty])
        writer.writerow(["TOTAL", "", "", total_value(stocks)])


def main():
    print("Stock Portfolio Tracker")
    print("Available:", ", ".join(prices))
    stocks = read_stocks()
    if not stocks:
        print("Nothing was entered.")
        return

    print()
    for name, qty in stocks.items():
        print(f"{name}: {qty} x ${prices[name]} = ${qty * prices[name]}")
    print(f"Total investment: ${total_value(stocks)}")

    if input("\nSave this to a CSV file? (y/n): ").strip().lower() == "y":
        try:
            save_report(stocks)
            print("Saved as portfolio.csv")
        except OSError as e:
            print("Couldn't save the file:", e)


if __name__ == "__main__":
    main()
