import math

def zero_count(nums):
    """
    Calculate the ratio of zeroes to non-zero integers in a given list.
    
    Args:
    nums (list): A list of integers.
    
    Returns:
    float: The ratio of zeroes to non-zero integers.
    """
    non_zero_count = sum(num != 0 for num in nums)
    return 0 if non_zero_count == 0 else non_zero_count / len(nums)

# Check function with provided data points
assert math.isclose(zero_count([0, 1, 2, -1, -5, 6, 0, -3, -2, 3, 4, 6, 8]), 0.181818, rel_tol=0.001)
assert math.isclose(zero_count([2, 1, 2, -1, -5, 6, 4, -3, -2, 3, 4, 6, 8]), 0.00, rel_tol=0.001)
assert math.isclose(zero_count([2, 4, -6, -9, 11, -12, 14, -5, 17]), 0.00, rel_tol=0.001)
