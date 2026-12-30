menu = {
    "Paneer Burger": {"price": 180, "category": "Snacks"},
    "Masala Dosa": {"price": 90, "category": "Breakfast"},
    "Veg Biryani": {"price": 220, "category": "Main Course"},
    "Tomato Soup": {"price": 110, "category": "Starters"},
    "Chocolate Brownie": {"price": 130, "category": "Dessert"},
    "Lemon Soda": {"price": 60, "category": "Drinks"},
}


def view_all_items(items):
    """Display all menu entries as a numbered list."""
    if not items:
        print("The menu is empty.")
        return

    print("\n--- Restaurant Menu ---")
    for number, (name, details) in enumerate(items.items(), start=1):
        print(
            f"{number}. {name} | Rs {details['price']:.2f} "
            f"| {details['category']}"
        )


def filter_by_category(items, category):
    """Display menu entries that match a category."""
    matches = {
        name: details
        for name, details in items.items()
        if details["category"].casefold() == category.casefold()
    }
    if matches:
        view_all_items(matches)
    else:
        print(f"No menu items found in category '{category}'.")


def search_by_name(items, dish_name):
    """Find a dish by name and display its price."""
    for name, details in items.items():
        if name.casefold() == dish_name.casefold():
            print(f"{name}: Rs {details['price']:.2f}")
            return
    print(f"Dish '{dish_name}' was not found.")


def main():
    while True:
        print("\n--- Menu Manager ---")
        print("1. View all items")
        print("2. Filter by category")
        print("3. Search by dish name")
        print("0. Exit")
        choice = input("Choose an option: ").strip()

        if choice == "1":
            view_all_items(menu)
        elif choice == "2":
            category = input("Enter a category: ").strip()
            filter_by_category(menu, category)
        elif choice == "3":
            dish_name = input("Enter a dish name: ").strip()
            search_by_name(menu, dish_name)
        elif choice == "0":
            print("Exiting the menu manager.")
            break
        else:
            print("Please choose 1, 2, 3, or 0.")


if __name__ == "__main__":
    main()