# Trip Cost Calculater

print("Welcome to the Trip Cost Calculater")

# Get info from the person
kilometers = float(input("How many kilometers are you driving? "))
fuel_usage = float(input("How many liters does your car use per kilometer? "))
fuel_price = float(input("What is the price per liter of fuel"))

# Calcualte fuel consumption and cost
total_fuel = kilometers * fuel_usage 
trip_cost = total_fuel * fuel_price

# Display results
print()
print("========== Trip Summary ==========")
print(f"Distance:       {kilometers:,.2f} km")
print(f"Fuel usage:     {total_fuel:,.2f} liters")
print(f"Fuel Price:     ${fuel_price:,.2f} per liter")
print("----------------------------------")
print(f"total cost:     ${trip_cost:,.2f}")
print("==================================")
print("Have a safe trip!")
