import math

def next_Perfect_Square(n):
    """
    Returns the smallest perfect square greater than n.
    """
    root = math.ceil(math.sqrt(n))
    return (root + 1) ** 2
