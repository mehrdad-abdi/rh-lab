import math

def next_Perfect_Square(num):
    """
    Find the next perfect square greater than the given number.

    :param num: The number to find the next perfect square for.
    :return: The next perfect square greater than num.
    """
    root = math.ceil(math.sqrt(num))
    return root * root

# Check function with provided data points
assert next_Perfect_Square(35) == 36
assert next_Perfect_Square(6) == 9
assert next_Perfect_Square(9) == 16
