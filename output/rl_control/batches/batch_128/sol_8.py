import math

def zero_count(nums):
    """
    Calculate the ratio of zeroes to non-zeroes in an array of integers.
    
    Args:
    nums (list): A list of integers.
    
    Returns:
    float: The ratio of zeroes to non-zeroes.
    """
    total_elements = len(nums)
    zero_count = nums.count(0)
    non_zero_count = total_elements - zero_count
    
    if non_zero_count == 0:
        return 0.0  # Avoid division by zero if all elements are zero
    
    ratio = zero_count / non_zero_count
    return ratio

# Check function with provided data points
def check_solution():
    assert math.isclose(zero_count([0, 1, 2, -1, -5, 6, 0, -3, -2, 3, 4, 6, 8]), 0.181818, rel_tol=0.001)
    assert math.isclose(zero_count([2, 1, 2, -1, -5, 6, 4, -3, -2, 3, 4, 6, 8]), 0.00, rel_tol=0.001)
    assert math.isclose(zero_count([2, 4, -6, -9, 11, -12, 14, -5, 17]), 0.00, rel_tol=0.001)
    print("All checks passed.")

check_solution()
