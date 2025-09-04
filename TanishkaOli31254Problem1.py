def is_leap(year):
    if(year % 4 == 0):
        if(year % 100 == 0):
            if(year % 400 == 0):
                return True
            else:
                return False
            
        else:
            return True
    else:
        return False
    

test_years = [1990,2100,2000,2200,1992,2003]
for year in test_years:
    print(f'{year}: {is_leap(year)}')