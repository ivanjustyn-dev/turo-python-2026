

def calculate_fuel_cost(distance, fuel_economy, fuel_price):
    liters_used = distance / fuel_economy
    total_fuel_cost = liters_used * fuel_price
    return total_fuel_cost

distance = float(input("Distance?:"))
fuel_economy = float(input("Fuel Economy?:"))
fuel_price = float(input("Fuel Price?:"))

total_cost = calculate_fuel_cost(distance , fuel_economy , fuel_price)
print("Total cost:", total_cost)