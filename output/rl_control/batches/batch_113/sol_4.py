import math

def zero_count(arr):
    """
    Calculate the ratio of zeroes to non-zero elements in the given array.
    
    Parameters:
    arr (list): A list of integers.
    
    Returns:
    float: The ratio of zeroes to non-zero elements.
    """
    total_elements = len(arr)
    zero_count = arr.count(0)
    non_zero_count = total_elements - zero_count
    
    if non_zero_count == 0:
        return 0.0  # To avoid division by zero
    
    ratio = zero_count / non_zero_count
    return ratio

# Check function with provided data points
def check_solution():
    assert math.isclose(zero_count([0, 1, 2, -1, -5, 6, 0, -3, -2, 3, 4, 6, 8]), 0.181818, rel_tol=0.001)
    assert math.isclose(zero_count([2, 1, 2, -1, -5, 6, 4, -3, -2, 3, 4, 6, 8]), 0.00, rel_tol=0.001)
    assert math.isclose(zero_count([2, 4, -6, -9, 11, -12, 14, -5, 17]), 0.00, rel_tol=0.001)
    print("All tests passed!")

check_solution()
