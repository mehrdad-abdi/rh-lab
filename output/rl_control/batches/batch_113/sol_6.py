import math

def zero_count(arr):
    """
    Calculate the ratio of zeroes to non-zeroes in an array of integers.
    
    Args:
    arr (list): A list of integers.
    
    Returns:
    float: The ratio of zeroes to non-zeroes.
    """
    if not arr:
        return 0.0
    
    zeroes_count = sum(1 for x in arr if x == 0)
    non_zeroes_count = sum(1 for x in arr if x != 0)
    
    return zeroes_count / non_zeroes_count

# Check function with provided data points
def check_solution():
    assert math.isclose(zero_count([0, 1, 2, -1, -5, 6, 0, -3, -2, 3, 4, 6, 8]), 0.181818, rel_tol=0.001)
    assert math.isclose(zero_count([2, 1, 2, -1, -5, 6, 4, -3, -2, 3, 4, 6, 8]), 0.00, rel_tol=0.001)
    assert math.isclose(zero_count([2, 4, -6, -9, 11, -12, 14, -5, 17]), 0.00, rel_tol=0.001)
    print("All tests passed!")

check_solution()
