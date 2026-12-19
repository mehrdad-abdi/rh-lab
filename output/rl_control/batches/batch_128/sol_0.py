def next_Perfect_Square(n):
    """
    Finds the next perfect square greater than the given number n.

    Args:
    n (int): The number to find the next perfect square for.

    Returns:
    int: The next perfect square.
    """
    root = int(n**0.5) + 1
    return root * root

# Check function with provided data points
assert next_Perfect_Square(35) == 36
assert next_Perfect_Square(6) == 9
assert next_Perfect_Square(9) == 16
