# Hardcoded dictionary of stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 330,
    "AMZN": 135
}

# Variable to store total investment
total_investment = 0

print("===== Stock Portfolio Tracker =====")
print("Available Stocks:")

# Display available stocks
for stock, price in stock_prices.items():
    print(f"{stock} : ${price}")

# Number of different stocks
num_stocks = int(input("\nEnter the number of different stocks you own: "))

# Loop for user input
for i in range(num_stocks):

    stock_name = input("\nEnter Stock Name: ").upper()

    if stock_name in stock_prices:

        quantity = int(input("Enter Quantity: "))

        investment = stock_prices[stock_name] * quantity

        total_investment += investment

        print(f"Investment in {stock_name}: ${investment}")

    else:
        print("Stock not found! Skipping...")

# Display total investment
print("\n==============================")
print(f"Total Investment Value = ${total_investment}")
print("==============================")

# Save result to a text file
choice = input("\nDo you want to save the result? (yes/no): ").lower()

if choice == "yes":

    with open("portfolio.txt", "w") as file:
        file.write("Stock Portfolio Tracker\n")
        file.write("-----------------------\n")
        file.write(f"Total Investment Value = ${total_investment}")

    print("Result saved successfully in 'portfolio.txt'.")

else:
    print("Result was not saved.")