def is_octagonal(n):
    """
    Calculate the nth octagonal number.
    
    Parameters:
    n (int): The position in the sequence of octagonal numbers.
    
    Returns:
    int: The nth octagonal number.
    """
    return n * (3 * n - 2)

# Test cases to verify the correctness of the function
assert is_octagonal(5) == 65
assert is_octagonal(10) == 280
assert is_octagonal(15) == 645
