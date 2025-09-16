# -------------------------------
# Basic Stock Tracker in Python
# -------------------------------

# Step 1: Define a dictionary of stock prices (hardcoded)
stock_prices = {
    "AAPL": 150,    # Apple
    "GOOGL": 145,   # Google
    "MSFT": 300,    # Microsoft
    "AMZN": 135,    # Amazon
    "TSLA": 250     # Tesla
}

# Step 2: Create a portfolio dictionary to store user's purchases
portfolio = {}

print("📈 Welcome to the Basic Stock Tracker")
print("Available stocks:", ", ".join(stock_prices.keys()))
print("Type 'done' when you are finished.\n")

# Step 3: Loop to take user input for stocks
while True:
    stock = input("Enter stock symbol (e.g., AAPL, TSLA) or 'done' to finish: ").upper()
    
    # Exit condition
    if stock == "DONE":
        break
    
    # Check if the stock exists in our dictionary
    if stock not in stock_prices:
        print("❌ Invalid stock symbol. Please try again.")
        continue
    
    # Ask user for quantity
    try:
        quantity = int(input(f"Enter quantity of {stock}: "))
    except ValueError:
        print("❌ Invalid input. Quantity must be a number.")
        continue
    
    # Calculate cost
    cost = stock_prices[stock] * quantity
    
    # Store in portfolio
    if stock in portfolio:
        # If stock already exists, update quantity & cost
        portfolio[stock]["quantity"] += quantity
        portfolio[stock]["cost"] += cost
    else:
        # If new stock, add it to portfolio
        portfolio[stock] = {"quantity": quantity, "cost": cost}
    
    print(f"✅ Added {quantity} shares of {stock} worth ${cost}\n")

# Step 4: Display summary report
print("\n---------- Portfolio Summary ----------")
grand_total = 0
for stock, details in portfolio.items():
    price = stock_prices[stock]
    quantity = details["quantity"]
    cost = details["cost"]
    print(f"{stock:6} | Qty: {quantity:3} | Price: ${price:<6} | Total: ${cost}")
    grand_total += cost

print("---------------------------------------")
print(f"Grand Total Investment: ${grand_total}")
print("📊 Thank you for using Stock Tracker!")
