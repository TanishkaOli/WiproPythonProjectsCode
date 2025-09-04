cnt, sum  = 0, 0
while cnt < 25:
    cnt+=1    
    if cnt % 5 == 0:
        continue
    print(' * ', end = '')
    sum += cnt 
    cnt += 1

print(f'\ncnt= {cnt} and sum= {sum}')