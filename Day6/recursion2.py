def recursive_sum(n):
    if n == 0:
        return 0  
    else:
        return n + recursive_sum(n - 1)  


if __name__ == '__main__':
    num = int(input("Enter a number: "))
    print(f"Sum from 0 to {num} is: {recursive_sum(num)}")
    print("\n---------------------------------")
