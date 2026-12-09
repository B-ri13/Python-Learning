# Take in the following three values from the user:
# 1. investment amount
# 2. interest rate in percentage
# 3. number of years to invest
#
# Calculate the future values and print them to the console.
#
#
#
investment = float(input("Enter the investment amount: $"))
interest_rate = float(input("Enter annual interest rate (%): "))
years = int(input("Enter number of years to invest: "))

future_value = investment * (1 + interest_rate / 100) ** years

print(f"Future investment value: ${future_value:.2f}")