def first_repeated_char(s):
    seen = set()
    for ch in s:
        if ch.isalnum():
            if ch in seen:
                return ch
            seen.add(ch)
    return -1


input_str = "_*12345673338910111213141516171820212223*"

result = first_repeated_char(input_str)
print(result)


#Test case 1
print(first_repeated_char("abcde12345fghij"))

#Test case 2
print(first_repeated_char("........."))

#Test case 3
print(first_repeated_char("__init__"))
