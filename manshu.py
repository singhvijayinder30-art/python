menu = {
    "cappuccino": 5.00,
    "coffee": 3.00,
    "sandwich": 6.00,
    "cake": 4.00
}

customer = input("Enter customer name: ")
item = input("Enter menu item: ").lower()
quantity = int(input("Enter quantity: "))

if item in menu:
    price = menu[item]
    total = price * quantity

    print("\nCustomer", customer, "is buying", quantity, "of", item)
    print("Total cost: $", format(total, ".2f"))
else:
    print("Sorry, item is not available.")