import os

print(f'Current directory: {os.getcwd()}')

newDir = 'daySeven'

if not os.path.exists(newDir):
    os.mkdir(newDir)

# Full paths
a_file = os.path.join(newDir, 'A')
b_file = os.path.join(newDir, 'B')

# Create file 'A' if it doesn't exist
if not os.path.exists(a_file):
    with open(a_file, 'w') as f:
        f.write("This is file A.")

# Show contents before renaming
print("Before rename:", os.listdir(newDir))

# Rename A → B (safely)
if os.path.exists(a_file) and not os.path.exists(b_file):
    os.rename(a_file, b_file)

# Show contents after renaming
print("After rename:", os.listdir(newDir))
