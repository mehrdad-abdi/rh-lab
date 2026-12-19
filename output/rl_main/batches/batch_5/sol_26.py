import math

def next_Perfect_Square(num):
    # Calculate the square root of the given number
    root = math.sqrt(num)
    # If the root is an integer, return the square of that root
    if root.is_integer():
        return int(root) ** 2
    # Otherwise, return the square of the next integer
    else:
        return int(math.ceil(root)) ** 2
