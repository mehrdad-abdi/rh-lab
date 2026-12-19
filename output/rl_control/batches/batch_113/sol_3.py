import math

def zero_count(nums):
    """
    Calculate the ratio of zeroes to non-zeroes in an array of integers.
    
    Args:
    nums (list): The list of integers to analyze.
    
    Returns:
    float: The ratio of zeroes to non-zeroes, rounded to 10 decimal places.
    """
    zero_count = nums.count(0)
    non_zero_count = sum(1 for num in nums if num != 0)
    if non_zero_count == 0:
        return 0.0
    ratio = zero_count / non_zero_count
    return round(ratio, 10)

# Check function with provided data points
assert math.isclose(zero_count([0, 1, 2, -1, -5, 6, 0, -3, -2, 3, 4, 6, 8]), 0.181818, rel_tol=0.001)
assert math.isclose(zero_count([2, 1, 2, -1, -5, 6, 4, -3, -2, 3, 4, 6, 8]), 0.00, rel_tol=0.001)
assert math.isclose(zero_count([2, 4, -6, -9, 11, -12, 14, -5, 17]), 0.00, rel_tol=0.001)
