# Using Generator Expression (Comprehension Syntax)

start, end, step = 1, 20, 2
myRangeGen = (x for x in range(start, end, step))

for i in myRangeGen:
    print(i, end=' ')
print()


# Using Function Syntax (yield)


def myRange(start, end, step):
    print("Custom range generator starting")
    if step == 0:
        raise ValueError("step cannot be 0")
    if step > 0:
        while start < end:
            print(f'Yielding: {start}')
            yield start
            start += step
    else:
        while start > end:
            print(f'Yielding: {start}')
            yield start
            start += step
    print("Custom range generator finished")

if __name__ == '__main__':
    for i in myRange(1, 10, 2):
        print(i, end=' ')
    print()
