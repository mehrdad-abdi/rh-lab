def is_octagonal(n):
    """
    Calculate the nth octagonal number.
    
    Args:
    n (int): The position of the octagonal number to calculate.
    
    Returns:
    int: The nth octagonal number.
    """
    if n < 1:
        return "Input must be a positive integer."
    octagonal_number = 3 * n * n - 2 * n
    return octagonal_number

# Test cases to verify the correctness of the function
assert is_octagonal(5) == 65
assert is_octagonal(10) == 280
assert is_octagonal(15) == 645
