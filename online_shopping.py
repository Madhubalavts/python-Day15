class OutOfStockError(Exception):
    """Custom exception for insufficient stock."""
    pass


# Store items (product → price, stock)
store = {
    "Laptop": {"price": 50000, "stock": 5},
    "Mouse": {"price": 500, "stock": 20},
    "Keyboard": {"price": 900, "stock": 10},
    "Headset": {"price": 1200, "stock": 8}
}

cart = {}  # User's cart


def add_to_cart():
    try:
        print("\nAvailable Products:")
        for item, details in store.items():
            print(f"{item} - ₹{details['price']} (Stock: {details['stock']})")

        product = input("\nEnter product name to add: ").strip()

        if product not in store:
            raise KeyError("Product not found in store!")

        quantity = int(input("Enter quantity: "))

        if quantity <= 0:
            raise ValueError("Quantity must be positive.")

        if quantity > store[product]["stock"]:
            raise OutOfStockError("Not enough stock available.")

        # Add to cart
        cart[product] = cart.get(product, 0) + quantity
        store[product]["stock"] -= quantity

        print(f"{quantity} x {product} added to cart!")

    except KeyError as e:
        print("Error:", e)
    except ValueError:
        print("Error: Please enter a valid number!")
    except OutOfStockError as e:
        print("Error:", e)


def remove_from_cart():
    try:
        if not cart:
            print("\nCart is empty!")
            return

        print("\nItems in Cart:")
        for item, qty in cart.items():
            print(f"{item} - {qty}")

        product = input("\nEnter product name to remove: ").strip()

        if product not in cart:
            raise KeyError("Item not in cart!")

        quantity = int(input("Enter quantity to remove: "))

        if quantity <= 0:
            raise ValueError("Quantity must be positive.")

        if quantity > cart[product]:
            raise ValueError("Removing more than present in cart!")

        cart[product] -= quantity
        store[product]["stock"] += quantity

        if cart[product] == 0:
            del cart[product]

        print(f"{quantity} x {product} removed from cart!")

    except KeyError as e:
        print("Error:", e)
    except ValueError as e:
        print("Error:", e)


def checkout():
    if not cart:
        print("\nCart is empty! Add items first.")
        return

    print("\n--- Checkout Summary ---")
    total = 0

    for item, qty in cart.items():
        price = store[item]["price"]
        cost = price * qty
        total += cost
        print(f"{item} - {qty} x ₹{price} = ₹{cost}")

    print(f"\nTotal Amount: ₹{total}")

    try:
        payment = float(input("Enter payment amount: ₹"))

        if payment < total:
            raise ValueError("Insufficient payment!")

        change = payment - total
        print(f"Payment successful! Your change: ₹{change:.2f}")
        cart.clear()  # Empty cart after checkout

    except ValueError as e:
        print("Error:", e)


# ==========================
# Main Menu
# ==========================

while True:
    print("\n🛒 Online Shopping Cart")
    print("1. Add Item to Cart")
    print("2. Remove Item from Cart")
    print("3. Checkout")
    print("4. Exit")

    try:
        choice = int(input("Enter your choice: "))

        if choice == 1:
            add_to_cart()
        elif choice == 2:
            remove_from_cart()
        elif choice == 3:
            checkout()
        elif choice == 4:
            print("Thank you for shopping! 😊")
            break
        else:
            print("Invalid option! Please choose 1–4.")
    except ValueError:
        print("Error: Please enter a valid numeric option!")
