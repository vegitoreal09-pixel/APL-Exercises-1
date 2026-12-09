EXCHANGE_RATE = 4100

amount_usd = float(input("Enter amount in USD: "))
amount_khr = amount_usd * EXCHANGE_RATE

print(f"Total amount: {amount_khr:,.2f} KHR")