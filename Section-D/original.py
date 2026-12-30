# Original AI-generated food delivery billing program

items = []
subtotal = 0

n = int(input("Enter number of items: "))

for i in range(n):
    name = input("Enter item name: ")
    price = float(input("Enter item price: "))
    items.append((name, price))
    subtotal += price

gst = subtotal * 0.18
delivery_fee = 30
orders = int(input("Enter previous order count: "))
discount = subtotal * 0.10 if orders > 5 else 0
final_amount = subtotal + gst + delivery_fee - discount

print("\n----- FOOD RECEIPT -----")
for name, price in items:
    print(name, "Rs", price)

print("Subtotal:", subtotal)
print("GST:", gst)
print("Delivery Fee:", delivery_fee)
print("Discount:", discount)
print("Final Amount:", final_amount)
