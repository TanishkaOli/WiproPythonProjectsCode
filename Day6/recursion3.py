def reverse_string(s):
    if len(s) == 0:
        return
    else:
        reverse_string(s[1:])  
        print(s[0], end='')      

# Example usage
if __name__ == '__main__':
    text = "hello"
    print("Original String:", text)
    print("Reversed string:")
    reverse_string(text)
    print("\n---------------------------------")
