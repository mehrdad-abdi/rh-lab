import math

def is_perfect_square(n):
    # If the number is negative, it cannot be a perfect square
    if n < 0:
        return False
    # Calculate the square root of the number
    root = math.sqrt(n)
    # Check if the square of the root is equal to the original number
    return root.is_integer()
