num, pos = 10, 2
res = 'ON' if num & 1 << pos else 'OFF'
print(f'{pos} bit on number {num} is {res}')