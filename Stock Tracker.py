def stock_tracker():

    stock_prices = {
        "AAPL": 180,
        "TESLA": 250,
        "NVDA": 450,
        "MSFT": 380,
        "AMZN": 145
    }

    portfolio = {}

    print("--- Stock Portfolio Tracker ---")
    print(f"Available stocks to track: {', '.join(stock_prices.keys())}\n")

    while True:

        ticker = input("Enter stock ticker (or type 'done' to calculate): ").upper()

        if ticker == 'DONE':
            break

        if ticker not in stock_prices:
            print("Stock not found in database.")
            continue

        try:
            quantity = int(input(f"Enter quantity of {ticker} shares owned: "))

            if quantity < 0:
                print("Quantity cannot be negative.")
                continue

            portfolio[ticker] = portfolio.get(ticker, 0) + quantity

        except ValueError:
            print("Invalid input. Please enter a whole number.")

    print("\n--- Portfolio Summary ---")

    total_portfolio_value = 0

    report_lines = [
        "Stock Portfolio Report\n",
        "Ticker | Quantity | Price | Total Value\n",
        "----------------------------------------\n"
    ]

    for ticker, qty in portfolio.items():

        price = stock_prices[ticker]

        total_stock_value = qty * price

        total_portfolio_value += total_stock_value

        line = f"{ticker:6} | {qty:8} | ${price:4} | ${total_stock_value}\n"

        print(line.strip())

        report_lines.append(line)

    summary_str = f"\nTotal Investment Value: ${total_portfolio_value}"

    print(summary_str)

    report_lines.append(summary_str)

    save_file = input("\nWould you like to save this report? (yes/no): ").lower()

    if save_file in ['yes', 'y']:

        with open("portfolio_report.txt", "w") as file:
            file.writelines(report_lines)

        print("Report saved successfully!")

# Run program
if __name__ == "__main__":
    stock_tracker()