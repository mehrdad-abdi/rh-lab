def is_octagonal(n):
    """
    Calculate the nth octagonal number.
    
    Parameters:
    - n: An integer representing the position in the sequence of octagonal numbers.
    
    Returns:
    - The nth octagonal number as an integer.
    """
    return 3 * n * n - 2 * n

# Check function with provided data points
assert is_octagonal(5) == 65
assert is_octagonal(10) == 280
assert is_octagonal(15) == 645
