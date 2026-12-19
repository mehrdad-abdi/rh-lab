def is_octagonal(n):
    """
    Calculate the nth octagonal number.
    
    Parameters:
    n (int): The position in the sequence of octagonal numbers.
    
    Returns:
    int: The nth octagonal number.
    """
    return 3 * n * n - 2 * n

# Test cases to verify the correctness of the function
assert is_octagonal(5) == 65
assert is_octagonal(10) == 280
assert is_octagonal(15) == 645
