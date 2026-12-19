import math

def zero_count(arr):
    """
    Calculate the ratio of zeroes to non-zeroes in an array.

    Parameters:
    arr (list): A list of integers.

    Returns:
    float: The ratio of zeroes to non-zeroes in the array.
    """
    total_count = len(arr)
    zero_count = arr.count(0)
    ratio = zero_count / total_count if total_count > 0 else 0
    return ratio

# Check function with provided data points
assert math.isclose(zero_count([0, 1, 2, -1, -5, 6, 0, -3, -2, 3, 4, 6, 8]), 0.181818, rel_tol=0.001)
assert math.isclose(zero_count([2, 1, 2, -1, -5, 6, 4, -3, -2, 3, 4, 6, 8]), 0.00, rel_tol=0.001)
assert math.isclose(zero_count([2, 4, -6, -9, 11, -12, 14, -5, 17]), 0.00, rel_tol=0.001)
