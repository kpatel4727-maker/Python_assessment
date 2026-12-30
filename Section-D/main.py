# Corrected food delivery billing program
def generate_bill():
    items = []
    subtotal = 0.0

    try:
        number_of_items = int(input("Enter number of food items: "))

        if number_of_items <= 0:
            print("Number of items must be greater than zero.")
            return

        for index in range(number_of_items):
            name = input(f"Enter name for item {index + 1}: ").strip()

            if not name:
                print("Item name cannot be empty.")
                return

            price = float(input("Enter item price (Rs): "))

            if price < 0:
                print("Price cannot be negative.")
                return

            items.append((name, price))
            subtotal += price

        previous_orders = int(input("Enter previous order count: "))

        if previous_orders < 0:
            print("Order count cannot be negative.")
            return

    except ValueError:
        print("Invalid input. Enter numbers where requested.")
        return

    gst = subtotal * 0.18
    delivery_fee = 30.0
    discount = subtotal * 0.10 if previous_orders > 5 else 0.0
    final_amount = subtotal + gst + delivery_fee - discount

    print("\n========== FOOD RECEIPT ==========")
    for name, price in items:
        print(f"{name:<22} Rs {price:>8.2f}")

    print("----------------------------------")
    print(f"{'Subtotal':<22} Rs {subtotal:>8.2f}")
    print(f"{'GST (18%)':<22} Rs {gst:>8.2f}")
    print(f"{'Delivery fee':<22} Rs {delivery_fee:>8.2f}")
    print(f"{'Loyalty discount':<22} Rs {discount:>8.2f}")
    print("----------------------------------")
    print(f"{'Final amount':<22} Rs {final_amount:>8.2f}")


if __name__ == "__main__":
    generate_bill()
