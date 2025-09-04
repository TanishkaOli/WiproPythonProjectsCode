def reverse_list(lst):
    if len(lst) == 0:
        return [] 
    else:
        return reverse_list(lst[1:]) + [lst[0]]  


if __name__ == '__main__':
    original_list = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    reversed_list = reverse_list(original_list)
    print(f"Original list: {original_list}")
    print(f"Reversed list: {reversed_list}")
    print("\n---------------------------------")
