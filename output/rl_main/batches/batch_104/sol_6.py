import math

def is_octagonal(n):
    # Calculate the potential value of k for the nth octagonal number
    k = (1 + math.sqrt(1 + 24 * n)) / 6
    # Check if k is an integer
    return k.is_integer()
