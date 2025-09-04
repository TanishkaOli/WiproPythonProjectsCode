'''
Name: Tanishka Oli  
ID: 31254  
Date: 18.07.2025  
Purpose: To demonstrate dictionary operations in Python such as accessing, updating, and adding key-value pairs.
'''

# Initial employee dictionary
employee = {
    "name": "Sudhakar",
    "position": "Manager",
    "Salary": 75000
}

# Accessing the 'position' key
print("Position:", employee["position"])

# Increasing salary by 10%
employee["Salary"] = employee["Salary"] + (employee["Salary"] * 10 / 100)
print("Updated Salary:", employee["Salary"])

# Adding a new key 'department'
employee["department"] = "Training"

# Displaying the updated dictionary
print(employee)
