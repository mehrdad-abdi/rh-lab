import math

def is_perfect_square(n):
    """
    Check if the given number is a perfect square.

    Args:
    n (int): The number to check.

    Returns:
    bool: True if n is a perfect square, False otherwise.
    """
    if n < 0:
        return False
    sqrt_n = math.isqrt(n)
    return sqrt_n * sqrt_n == n
