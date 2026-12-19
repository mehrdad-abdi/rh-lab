def last_Digit(n):
    """
    Find the last digit of a given number n.

    Args:
    n (int): The number to find the last digit of.

    Returns:
    int: The last digit of n.
    """
    return abs(n) % 10

# Check function with provided data points
assert last_Digit(123) == 3
assert last_Digit(25) == 5
assert last_Digit(30) == 0
