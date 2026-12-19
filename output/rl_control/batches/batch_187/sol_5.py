import math

def next_Perfect_Square(n):
    """
    Find the next perfect square greater than the given number n.
    
    :param n: Integer
    :return: Integer, the next perfect square
    """
    root = math.isqrt(n) + 1
    return root * root

# Check function with provided data points
assert next_Perfect_Square(35) == 36
assert next_Perfect_Square(6) == 9
assert next_Perfect_Square(9) == 16
