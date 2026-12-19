import math

def zero_count(arr):
    """
    Calculate the ratio of zeroes to non-zeroes in the given array of integers.
    
    Parameters:
    arr (list of int): The array of integers.
    
    Returns:
    float: The ratio of zeroes to non-zeroes.
    """
    total_elements = len(arr)
    zeroes_count = arr.count(0)
    non_zeroes_count = total_elements - zeroes_count
    
    if non_zeroes_count == 0:
        return 0.0  # To avoid division by zero
    
    return zeroes_count / non_zeroes_count

# Check function with provided data points
def check():
    assert math.isclose(zero_count([0, 1, 2, -1, -5, 6, 0, -3, -2, 3, 4, 6, 8]), 0.181818, rel_tol=0.001)
    assert math.isclose(zero_count([2, 1, 2, -1, -5, 6, 4, -3, -2, 3, 4, 6, 8]), 0.00, rel_tol=0.001)
    assert math.isclose(zero_count([2, 4, -6, -9, 11, -12, 14, -5, 17]), 0.00, rel_tol=0.001)
    print("All checks passed.")

check()
