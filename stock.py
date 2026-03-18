def get_stock_prices():
    return {
        "AAPL": 180,
        "TSLA": 250,
        "GOOG": 140,
        "MSFT": 320,
        "AMZN": 150
    }


def get_user_portfolio(stock_prices):
    portfolio = {}
    total_value = 0

    print("📊 Stock Portfolio Tracker")
    print("Available Stocks:", ", ".join(stock_prices.keys()))

    while True:
        stock = input("\nEnter stock name (or 'done' to finish): ").upper()

        if stock == "DONE":
            break

        if stock not in stock_prices:
            print("❌ Invalid stock name. Try again.")
            continue

        try:
            quantity = int(input("Enter quantity: "))
            if quantity <= 0:
                print("❌ Quantity must be greater than 0.")
                continue
        except ValueError:
            print("❌ Please enter a valid number.")
            continue

        price = stock_prices[stock]
        investment = price * quantity

        # Store details
        portfolio[stock] = {
            "quantity": quantity,
            "price": price,
            "investment": investment
        }

        total_value += investment

    return portfolio, total_value


def display_portfolio(portfolio, total_value):
    print("\n📁 Portfolio Summary")
    print("-" * 35)

    if not portfolio:
        print("No stocks entered.")
        return

    for stock, details in portfolio.items():
        print(f"{stock}")
        print(f"  Quantity : {details['quantity']}")
        print(f"  Price    : {details['price']}")
        print(f"  Value    : {details['investment']}")
        print("-" * 35)

    print("💰 Total Investment Value:", total_value)


def main():
    prices = get_stock_prices()
    portfolio, total = get_user_portfolio(prices)
    display_portfolio(portfolio, total)


if __name__ == "__main__":
    main()