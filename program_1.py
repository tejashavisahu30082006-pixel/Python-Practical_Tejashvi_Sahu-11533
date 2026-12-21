from billing_utils import (
    display_inventory,
    add_to_cart,
    calculate_bill,
    print_invoice
)

inventory = {
    "P101": {
        "name": "Laptop",
        "price": 50000,
        "stock": 5,
        "category": "Electronics"
    },
    "P102": {
        "name": "Mouse",
        "price": 800,
        "stock": 10,
        "category": "Electronics"
    },
    "P103": {
        "name": "Shoes",
        "price": 2000,
        "stock": 8,
        "category": "Fashion"
    }
}

cart = []
promotional_items = ["Electronics", "Fashion"]

while True:
    print("\n===== SHOPPING MENU =====")
    print("1. Display Inventory")
    print("2. Add Item to Cart")
    print("3. Generate Bill")
    print("4. Exit")

    try:
        choice = int(input("Enter your choice: "))
    except ValueError:
        print("Please enter a valid number.")
        continue

    if choice == 1:
        display_inventory(inventory)

    elif choice == 2:
        code = input("Enter product code: ").upper()

        try:
            quantity = int(input("Enter quantity: "))
            add_to_cart(inventory, cart, code, quantity)
        except ValueError:
            print("Enter a valid quantity.")

    elif choice == 3:
        if len(cart) == 0:
            print("Your cart is empty.")
        else:
            bill = calculate_bill(cart, promotional_items)
            print_invoice(cart, bill)

    elif choice == 4:
        print("Thank you for shopping!")
        break

    else:
        print("Invalid choice!")