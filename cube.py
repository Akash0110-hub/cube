import sys

# Check if argument is provided
if len(sys.argv) != 2:
    print("Usage: python cube.py <number>")
    sys.exit(1)

# Read input from command line
num = int(sys.argv[1])

# Calculate cube
cube = num ** 3

# Display output
print(f"Cube of {num} is {cube}")
