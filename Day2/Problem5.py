'''
    Name: Tanishka Oli
    ID:  31254
    Date: 10 July 2025
    Purpose: To display the price range of a selected shopping 
    item from a predefined list.
'''


item = input("Enter item name (e.g., Laptop, Shoes, Watch): ").strip().lower()

if item == 'laptop':
    print("Price Range: ₹30,000 – ₹1,50,000")
elif item == 'shoes':
    print("Price Range: ₹500 – ₹10,000")
elif item == 'watch':
    print("Price Range: ₹200 – ₹50,000")
else:
    print("Item not in the shopping list.")