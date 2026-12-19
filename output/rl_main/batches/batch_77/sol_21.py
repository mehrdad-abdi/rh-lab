import math

def next_Perfect_Square(n):
    root = math.isqrt(n)  # Get the integer square root of n
    root += 1  # Increment the root by 1
    return root * root  # Return the next perfect square
