import math

def next_Perfect_Square(n):
    """Returns the next perfect square greater than the given number n."""
    return (math.ceil(math.sqrt(n)) ** 2)
