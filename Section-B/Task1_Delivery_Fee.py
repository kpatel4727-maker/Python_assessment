def main():
    try:
        order_value = float(input("Enter order value (Rs): "))
        distance = float(input("Enter delivery distance (km): "))
    except ValueError:
        print("Error: Please enter numeric values.")
        return

    if order_value < 0 or distance < 0:
        print("Error: Order value and distance cannot be negative.")
        return

    if order_value >= 500:
        delivery_fee = 0
    elif distance <= 5:
        delivery_fee = 30
    else:
        delivery_fee = 60

    final_amount = order_value + delivery_fee

    print("\n========== FINAL BILL ==========")
    print(f"Item Total:       Rs {order_value:.2f}")
    print(f"Delivery Fee:     Rs {delivery_fee:.2f}")
    print("--------------------------------")
    print(f"Final Amount:     Rs {final_amount:.2f}")
    print("================================")


if __name__ == "__main__":
    main()
