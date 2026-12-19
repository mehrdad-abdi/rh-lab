import math

def zero_count(array):
    """
    Calculate the ratio of zeroes to non-zeroes in an array.

    Args:
    array (list of int): The input array of integers.

    Returns:
    float: The ratio of zeroes to non-zeroes.
    """
    zeroes = sum(1 for x in array if x == 0)
    total_elements = len(array)
    ratio = zeroes / total_elements if total_elements > 0 else 0.0
    return ratio

# Test cases
assert math.isclose(zero_count([0, 1, 2, -1, -5, 6, 0, -3, -2, 3, 4, 6, 8]), 0.181818, rel_tol=0.001)
assert math.isclose(zero_count([2, 1, 2, -1, -5, 6, 4, -3, -2, 3, 4, 6, 8]), 0.00, rel_tol=0.001)
assert math.isclose(zero_count([2, 4, -6, -9, 11, -12, 14, -5, 17]), 0.00, rel_tol=0.001)
