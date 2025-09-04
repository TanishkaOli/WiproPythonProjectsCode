item = input("Enter item (Laptop, Shoes, Watch): ").strip().lower()

if item == "laptop":
    print("Price Range: ₹30,000 – ₹1,50,000")
elif item == "shoes":
    print("Price Range: ₹500 – ₹10,000")
elif item == "watch":
    print("Price Range: ₹200 – ₹50,000")
else:
    print("Item not in the list.")