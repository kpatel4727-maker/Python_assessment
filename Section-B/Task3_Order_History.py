import json

FILE_NAME = "orders.json"


def load_orders():
    try:
        with open(FILE_NAME, "r", encoding="utf-8") as file:
            orders = json.load(file)
            if not isinstance(orders, list):
                print("Order file format is invalid; starting with an empty list.")
                return []
            return orders
    except FileNotFoundError:
        return []
    except json.JSONDecodeError:
        print("The order file contains invalid JSON; starting with an empty list.")
        return []


def save_orders(orders):
    with open(FILE_NAME, "w", encoding="utf-8") as file:
        json.dump(orders, file, indent=4)


def add_order():
    orders = load_orders()
    customer = input("Enter customer name: ").strip()
    if not customer:
        print("Customer name cannot be empty.")
        return

    items_text = input("Enter items separated by commas: ")
    items = [item.strip() for item in items_text.split(",") if item.strip()]
    if not items:
        print("Please enter at least one item.")
        return

    try:
        total_amount = float(input("Enter total amount (Rs): "))
        if total_amount < 0:
            print("Total amount cannot be negative.")
            return
    except ValueError:
        print("ValueError: Total amount must be numeric.")
        return

    status = input("Enter order status: ").strip() or "Pending"
    order = {
        "customer": customer,
        "items": items,
        "total_amount": total_amount,
        "status": status,
    }
    orders.append(order)
    save_orders(orders)
    print("Order saved successfully.")


def view_orders():
    orders = load_orders()
    if not orders:
        print("No orders found.")
        return

    print("\n========== ORDER HISTORY ==========")
    for number, order in enumerate(orders, start=1):
        print(f"\nOrder {number}")
        print("Customer:", order.get("customer", "Unknown"))
        print("Items:", ", ".join(order.get("items", [])))
        print(f'Total: Rs {order.get("total_amount", 0):.2f}')
        print("Status:", order.get("status", "Unknown"))


def main():
    while True:
        print("\n===== ORDER HISTORY LOGGER =====")
        print("1. Add new order")
        print("2. View orders")
        print("0. Exit")
        choice = input("Enter choice: ").strip()

        if choice == "1":
            add_order()
        elif choice == "2":
            view_orders()
        elif choice == "0":
            print("Exiting.")
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
