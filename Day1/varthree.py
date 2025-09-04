"""
Name: Tanishka Oli  
ID: 31254  
Date: 10.07.25  
Purpose: To demonstrate the use of formatted strings (f-strings) in Python to display 
         variable values along with their memory addresses using the id() function.
         It includes integer, float, and multiline string types.
"""

var = 10
print(f'1. value of var is {var} @ {id(var)}')  # format string with integer and id()

var = 10.234
print(f'2. value of var is {var}  @ {id(var)}')  # format string with float and id()

# Triple-quoted multiline string
var = '''Some         
		string here 
		one multiple lines '''
print(f'3. value of var is "{var}"  @ {id(var)}')  # format string with multiline and id()
