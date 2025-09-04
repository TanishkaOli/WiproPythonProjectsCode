import argparse
import os
from datetime import datetime

parser = argparse.ArgumentParser(description="Process some options.")

parser.add_argument('-l', '--list', action='store_true', help='List files and directories')
parser.add_argument('-d', '--date', action='store_true', help="Display today's date")
parser.add_argument('-e', '--echo', type=str, help="Display the given string")

# Parse the arguments
args = parser.parse_args()

# Handle each option
if args.list:
    print("Listing files and directories:")
    os.system('ls')

if args.date:
    print("Today's date is:", datetime.now().strftime("%Y-%m-%d"))

if args.echo:
    print("Echoed string:", args.echo)