import json
import os

FILE_NAME = "capstone_orders.json"


class Order:
    def __init__(self, order_id, customer_name, items, total_amount, status="Pending"):
        self.order_id = order_id
        self.customer_name = customer_name
        self.items = items
        self.total_amount = total_amount
        self.status = status

    def to_dict(self):
        return {
            "order_id": self.order_id,
            "customer_name": self.customer_name,
            "items": self.items,
            "total_amount": self.total_amount,
            "status": self.status,
        }


def load_orders():
    try:
        with open(FILE_NAME, "r", encoding="utf-8") as file:
            data = json.load(file)
        if not isinstance(data, list):
            print("Order data has an unexpected format. Starting with no orders.")
            return []
        orders = []
        for item in data:
            orders.append(Order(
                int(item["order_id"]),
                item["customer_name"],
                item["items"],
                float(item["total_amount"]),
                item.get("status", "Pending"),
            ))
        return orders
    except FileNotFoundError:
        print("No previous order file found. Starting with an empty order list.")
        return []
    except (json.JSONDecodeError, ValueError, KeyError, TypeError) as error:
        print(f"Could not load order data ({error}). Starting with an empty list.")
        return []


def save_orders(orders):
    temporary_file = FILE_NAME + ".tmp"
    with open(temporary_file, "w", encoding="utf-8") as file:
        json.dump([order.to_dict() for order in orders], file, indent=4)
    os.replace(temporary_file, FILE_NAME)


def place_order(orders):
    print("\n--- Place New Order ---")
    customer_name = input("Customer name: ").strip()
    if not customer_name:
        print("Customer name cannot be empty.")
        return

    items_text = input("Food items (comma-separated): ")
    items = [item.strip() for item in items_text.split(",") if item.strip()]
    if not items:
        print("Enter at least one food item.")
        return

    try:
        total_amount = float(input("Total amount (Rs): "))
        if total_amount <= 0:
            print("Total amount must be greater than zero.")
            return
    except ValueError:
        print("Invalid amount. Please enter a numeric value.")
        return

    next_id = max((order.order_id for order in orders), default=0) + 1
    order = Order(next_id, customer_name, items, total_amount)
    orders.append(order)

    try:
        save_orders(orders)
    except OSError as error:
        orders.pop()
        print(f"Could not save the order: {error}")
        return

    print(f"Order placed successfully. Your Order ID is {next_id}.")


def view_orders(orders):
    print("\n==================== ALL ORDERS ====================")
    if not orders:
        print("No orders available.")
        return

    print(f"{'Order ID':<10}{'Customer':<20}{'Item Count':<13}{'Total (Rs)':<14}Status")
    print("-" * 75)
    for order in orders:
        status = order.status.upper()
        if order.status.casefold() == "delivered":
            status = f"* {status} *"
        print(
            f"{order.order_id:<10}{order.customer_name:<20}"
            f"{len(order.items):<13}{order.total_amount:<14.2f}{status}"
        )


def search_order(orders):
    try:
        order_id = int(input("Enter order ID: "))
    except ValueError:
        print("Order ID must be numeric.")
        return

    for order in orders:
        if order.order_id == order_id:
            print("\nOrder found")
            print("Order ID:", order.order_id)
            print("Customer:", order.customer_name)
            print("Items:", ", ".join(order.items))
            print(f"Total amount: Rs {order.total_amount:.2f}")
            print("Status:", order.status)
            return
    print("No order found with that ID.")


def main():
    orders = load_orders()
    while True:
        print("\n===== FOOD DELIVERY ORDER MANAGEMENT =====")
        print("1. Place New Order")
        print("2. View All Orders")
        print("3. Search Order by ID")
        print("4. Exit")
        choice = input("Choose an option: ").strip()

        if choice == "1":
            place_order(orders)
        elif choice == "2":
            view_orders(orders)
        elif choice == "3":
            search_order(orders)
        elif choice == "4":
            try:
                save_orders(orders)
                print("Orders saved. Goodbye!")
            except OSError as error:
                print(f"Warning: orders could not be saved: {error}")
            break
        else:
            print("Invalid option. Choose 1, 2, 3 or 4.")


if __name__ == "__main__":
    main()
