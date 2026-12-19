import math

def next_Perfect_Square(number):
    # Calculate the square root of the number
    root = math.sqrt(number)
    # If the root is an integer, the next perfect square is the square of the next integer
    if root.is_integer():
        return (int(root) + 1) ** 2
    # If the root is not an integer, the next perfect square is the square of the next integer
    else:
        return (int(root) + 1) ** 2
