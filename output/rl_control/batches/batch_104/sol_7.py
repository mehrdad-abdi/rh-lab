def is_octagonal(n):
    """
    Calculate the nth octagonal number.
    
    Args:
    n (int): The position of the octagonal number to calculate.
    
    Returns:
    int: The nth octagonal number.
    """
    if n < 1:
        raise ValueError("n must be a positive integer")
    return 3 * n * n - 2 * n

# Check function with provided data points
assert is_octagonal(5) == 65
assert is_octagonal(10) == 280
assert is_octagonal(15) == 645
