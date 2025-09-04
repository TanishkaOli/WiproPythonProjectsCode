def reverse_number(n, rev=0):
    if n == 0:
        return rev  
    else:
        return reverse_number(n // 10, rev * 10 + n % 10)


if __name__ == '__main__':
    num = int(input("Enter a number: "))
    reversed_num = reverse_number(num)
    print(f"Reversed number: {reversed_num}")
    print("\n---------------------------------")
