import math

def zero_count(arr):
    """
    Calculate the ratio of zeroes to non-zeroes in an array of integers.
    
    Args:
    arr (list): A list of integers.
    
    Returns:
    float: The ratio of zeroes to non-zeroes. If there are no non-zero elements,
           returns 0.0.
    """
    if not arr:  # Check if the array is empty
        return 0.0
    
    zero_count = sum(1 for num in arr if num == 0)
    non_zero_count = sum(1 for num in arr if num != 0)
    
    if non_zero_count == 0:
        return 0.0
    
    return zero_count / non_zero_count

# Test cases
assert math.isclose(zero_count([0, 1, 2, -1, -5, 6, 0, -3, -2, 3, 4, 6, 8]), 0.181818, rel_tol=0.001)
assert math.isclose(zero_count([2, 1, 2, -1, -5, 6, 4, -3, -2, 3, 4, 6, 8]), 0.00, rel_tol=0.001)
assert math.isclose(zero_count([2, 4, -6, -9, 11, -12, 14, -5, 17]), 0.00, rel_tol=0.001)
