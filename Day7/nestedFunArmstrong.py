def checkArmstrongNumber():
    def isArmstrong(num):
        
        digits = str(num)
        power = len(digits)
        total = sum(int(d) ** power for d in digits)
        return total == num

    num = int(input("Enter a number to check if it's an Armstrong number: "))
    
    if isArmstrong(num):
        print(f"{num} is an Armstrong number i.e. True")
    else:
        print(f"{num} is not an Armstrong number i.e. False")


checkArmstrongNumber()
