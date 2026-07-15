# Pizza Order Cost Calculator
# This script calculates the total cost of a pizza order
# based on size, number of toppings, and delivery distance.

# 1) Gather user input.
size = input("Enter pizza size (small or large): ").strip().lower()
toppings = int(input("Enter number of extra toppings: ").strip())
distance = float(input("Enter delivery distance in miles: ").strip())

# 2) Determine base pizza cost using conditional statements.
if size == "small":
    base_cost = 8
elif size == "large":
    base_cost = 12
else:
    print("Invalid pizza size. Please enter 'small' or 'large'.")
    raise SystemExit(1)

# 3) Calculate topping cost.
topping_cost = toppings * 1

# 4) Calculate delivery fee.
# Pickup (0 miles) has no delivery fee.
if distance <= 0:
    delivery_fee = 0
elif distance <= 5:
    delivery_fee = 2
else:
    delivery_fee = 2 + (distance - 5) * 1

# 5) Calculate total order cost.
total_cost = base_cost + topping_cost + delivery_fee

# 6) Display the result with an f-string.
print(f"Total order cost: ${total_cost:.2f}")
