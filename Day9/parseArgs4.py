import argparse
parse = argparse.ArgumentParser(description='Validating User for voting')
parse.add_argument('-a', '--add', nargs=2, type= float, help='Add numbers')
parse.add_argument('-s', '--sub', nargs=2, type= float, help='Sub numbers')
parse.add_argument('-m', '--mul', nargs=2, type= float, help='Multiply numbers')
parse.add_argument('-d', '--div', nargs=2, type=float, help='Divide numbers')


args = parse.parse_args()
 
if args.add: #true or false if option is given or not
    print(f'Adding {args.add[0]} {args.add[1]} --> res {args.add[0] + args.add[1]}')
if args.sub:
    print(f'Subtracting {args.sub[0]} {args.sub[1]} --> res {args.sub[0] - args.sub[1]}')
if args.mul:
    print(f'Multiplying {args.mul[0]} {args.mul[1]} --> res {args.mul[0] * args.mul[1]}')
if args.div:
    print(f'Dividing {args.div[0]} {args.div[1]} --> res {args.div[0] // args.div[1]}')