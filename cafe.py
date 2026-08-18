menu = {
    "cappuccino": 50,
    "coffee": 30,
    "sandwich": 70,
    "tea": 20,
    "cake": 400
}

customer_name = input("Enter customer name: ")

print("\n--- Cafe Menu ---")
for item, price in menu.items():
    print(item.title(), ":", "Rs", format(price, ".2f"))

item = input("\nEnter menu item: ").lower()
quantity = int(input("Enter quantity: "))

if item in menu:
    price = menu[item]
    total_cost = price * quantity

    print("\n--- Order Details ---")
    print("Customer", customer_name, "is buying", quantity, item + ".")
    print("Total cost: Rs", format(total_cost, ".2f"))

else:
    print("Sorry, this item is not available.")