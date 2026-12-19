def is_octagonal(n):
    """
    Calculate the nth octagonal number.

    Args:
    n (int): The position in the sequence of octagonal numbers.

    Returns:
    int: The nth octagonal number.
    """
    if n < 1:
        return None  # Octagonal numbers are not defined for negative positions
    return 3 * n * n - 2 * n

# Check function with provided data points
assert is_octagonal(5) == 65
assert is_octagonal(10) == 280
assert is_octagonal(15) == 645
