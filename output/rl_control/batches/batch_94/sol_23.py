import math

def zero_count(numbers):
    """
    Calculate the ratio of zeroes to non-zero elements in a list of integers.
    
    Parameters:
    numbers (list): A list of integers.
    
    Returns:
    float: The ratio of zeroes to non-zero elements.
    """
    total_elements = len(numbers)
    zeroes_count = numbers.count(0)
    non_zero_count = total_elements - zeroes_count
    
    if non_zero_count == 0:
        return 0.0
    
    ratio = zeroes_count / non_zero_count
    return ratio

# Check function with provided data points
assert math.isclose(zero_count([0, 1, 2, -1, -5, 6, 0, -3, -2, 3, 4, 6, 8]), 0.181818, rel_tol=0.001)
assert math.isclose(zero_count([2, 1, 2, -1, -5, 6, 4, -3, -2, 3, 4, 6, 8]), 0.00, rel_tol=0.001)
assert math.isclose(zero_count([2, 4, -6, -9, 11, -12, 14, -5, 17]), 0.00, rel_tol=0.001)
