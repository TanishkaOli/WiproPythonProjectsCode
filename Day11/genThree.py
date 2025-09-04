def evenGenerator(start, end):
    for x in range(start, end + 1):
        if x % 2 == 0:
            yield x


            
if __name__ == '__main__':
    start, end = 1, 10
    res = evenGenerator(start, end)

    # Uncomment to debug step-by-step
    '''
    print(f'Generator Object: {res}')
    resTemp = next(res)
    print(f'Next Value: {resTemp}')
    resTemp = next(res)
    print(f'Next Value: {resTemp}')
    # Keep calling until StopIteration
    '''

    for i in res:
        print(f'Got Even Number: {i}')
