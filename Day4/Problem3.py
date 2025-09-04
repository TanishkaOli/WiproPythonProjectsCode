# Problem 3: Display item details and total bill
# Purpose: To compute total cost of items bought based on quantity and unit price


items = [['Jim Jam Pops', 35.7], ['Bourbon', 23.3], ['Krack Jack', 15.0],
         ['Dark Fantasy', 12.0], ['Five Star', 20.0]]
quantities = [4, 2, 6, 5, 3]
total = 0

print("Item\t\tPrice\tQty\tTotal")
for i in range(len(items)):
    name = items[i][0]
    price = items[i][1]
    qty = quantities[i]
    cost = price * qty
    total += cost
    print(f"{name:<15} {price:<6} {qty:<4} {cost:.2f}")

print("-"*50)
print(f"Total sum: ₹{total:.2f}")

print("\n" + "="*50 + "\n")