import math

def next_Perfect_Square(n):
    root = math.isqrt(n)  # Calculate the integer square root of n
    next_root = root + 1   # Increment the square root by 1
    return next_root ** 2  # Return the next perfect square
