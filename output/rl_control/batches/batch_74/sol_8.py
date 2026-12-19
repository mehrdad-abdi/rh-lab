import math

def zero_count(arr):
    """
    Calculate the ratio of zeroes to non-zeroes in an array of integers.
    
    Args:
    arr (list): A list of integers.
    
    Returns:
    float: The ratio of zeroes to non-zeroes, rounded to 6 decimal places.
    """
    zeroes = arr.count(0)
    non_zeroes = len(arr) - zeroes
    ratio = zeroes / non_zeroes if non_zeroes > 0 else 0
    return round(ratio, 6)

# Test cases
assert math.isclose(zero_count([0, 1, 2, -1, -5, 6, 0, -3, -2, 3, 4, 6, 8]), 0.181818, rel_tol=0.001)
assert math.isclose(zero_count([2, 1, 2, -1, -5, 6, 4, -3, -2, 3, 4, 6, 8]), 0.00, rel_tol=0.001)
assert math.isclose(zero_count([2, 4, -6, -9, 11, -12, 14, -5, 17]), 0.00, rel_tol=0.001)
