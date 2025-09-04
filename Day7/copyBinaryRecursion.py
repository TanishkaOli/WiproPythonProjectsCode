import shutil
import os

# Define source and destination paths
src = '/home/anshu/Desktop/workspace/WIPRO/Day6/binaryRecursion.py'
dest = '/home/anshu/Desktop/workspace/WIPRO/Day7/binaryRecursion.py'

# Copy the file only if it doesn't already exist
if not os.path.exists(dest):
    shutil.copy(src, dest)
    print("File copied successfully!")
else:
    print("File already exists in the current directory.")
