def checkNumberPalindrome():
    def isPalindrome(num):
        
        num_str = str(num)
        return num_str == num_str[::-1]

    num = int(input("Enter a number to check if it's a palindrome: "))
    
    if isPalindrome(num):
        print(f"{num} is a palindrome.")
    else:
        print(f"{num} is not a palindrome.")


checkNumberPalindrome()
