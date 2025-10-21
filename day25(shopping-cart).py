# Day 25 - Simple shopping cart
catalog = {"apple": 40, "bread": 65, "milk": 20, "eggs": 10}
cart = []
while True:
    item = input("Item to add (or 'done'): ").lower()
    if item == "done":
        break
    if item in catalog:
        cart.append(item)
        print(item, "added")
    else:
        print("Not found")
total = sum(catalog[i] for i in cart)
print("Cart:", cart)
print(f"Total: ${total:.2f}")
print("Thank you for shopping with us!")