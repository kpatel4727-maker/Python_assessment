import csv
import os

FILE_NAME = "riders.csv"


class Rider:
    def __init__(self, rider_id, name, status="Available", total_deliveries=0):
        self.rider_id = rider_id
        self.name = name
        self.status = status
        self.total_deliveries = total_deliveries
        self.current_order_id = ""

    def assign_order(self, order_id):
        if self.status == "On Delivery":
            print(f"{self.name} already has an active delivery.")
            return
        self.status = "On Delivery"
        self.current_order_id = order_id
        print(f"Order {order_id} assigned to {self.name}.")

    def complete_delivery(self):
        if self.status != "On Delivery":
            print(f"{self.name} has no active delivery.")
            return
        self.total_deliveries += 1
        self.status = "Available"
        self.current_order_id = ""
        print(f"{self.name} completed the delivery.")

    def display_info(self):
        print(
            f"ID: {self.rider_id} | Name: {self.name} | "
            f"Status: {self.status} | Completed deliveries: {self.total_deliveries}"
        )


def save_riders(riders):
    with open(FILE_NAME, "w", newline="", encoding="utf-8") as file:
        fieldnames = ["rider_id", "name", "status", "total_deliveries"]
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        for rider in riders:
            writer.writerow({
                "rider_id": rider.rider_id,
                "name": rider.name,
                "status": rider.status,
                "total_deliveries": rider.total_deliveries,
            })


def load_riders():
    if os.path.exists(FILE_NAME):
        try:
            with open(FILE_NAME, "r", newline="", encoding="utf-8") as file:
                reader = csv.DictReader(file)
                riders = [
                    Rider(
                        int(row["rider_id"]),
                        row["name"],
                        row["status"],
                        int(row["total_deliveries"]),
                    )
                    for row in reader
                ]
                if riders:
                    return riders
        except (ValueError, KeyError, csv.Error) as error:
            print(f"Could not read rider data ({error}); loading sample riders.")

    return [
        Rider(1, "Rahul"),
        Rider(2, "Amit"),
        Rider(3, "Priya"),
    ]


def find_rider(riders, rider_id):
    return next((rider for rider in riders if rider.rider_id == rider_id), None)


def main():
    riders = load_riders()

    while True:
        print("\n===== DELIVERY RIDER SYSTEM =====")
        print("1. Display riders")
        print("2. Assign order")
        print("3. Complete delivery")
        print("0. Save and exit")
        choice = input("Enter choice: ").strip()

        if choice == "1":
            for rider in riders:
                rider.display_info()
        elif choice == "2":
            try:
                rider_id = int(input("Enter rider ID: "))
            except ValueError:
                print("Rider ID must be a number.")
                continue
            rider = find_rider(riders, rider_id)
            if rider is None:
                print("Rider not found.")
            else:
                order_id = input("Enter order ID: ").strip()
                if order_id:
                    rider.assign_order(order_id)
                else:
                    print("Order ID cannot be empty.")
        elif choice == "3":
            try:
                rider_id = int(input("Enter rider ID: "))
            except ValueError:
                print("Rider ID must be a number.")
                continue
            rider = find_rider(riders, rider_id)
            if rider is None:
                print("Rider not found.")
            else:
                rider.complete_delivery()
        elif choice == "0":
            save_riders(riders)
            print(f"Rider data saved to {FILE_NAME}.")
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
