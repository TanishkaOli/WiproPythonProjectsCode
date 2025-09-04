marks = [35, 78, 60, 39, 90, 22, 40]

# Use lambda with map to determine Pass or Fail
results = list(map(lambda m: "Pass" if m >= 40 else "Fail", marks))

print(f'Marks  : {marks}')
print(f'Results: {results}')
