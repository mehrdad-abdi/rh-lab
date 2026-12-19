import math

def zero_count(arr):
    """
    Calculate the ratio of zeroes to non-zero elements in an array of integers.
    
    :param arr: List of integers
    :return: Ratio of zeroes to non-zero elements as a float
    """
    total_elements = len(arr)
    non_zero_count = sum(1 for x in arr if x != 0)
    if total_elements == 0:
        return 0
    return non_zero_count / total_elements

# Check function to verify the correctness of the solution
def check_solution():
    assert math.isclose(zero_count([0, 1, 2, -1, -5, 6, 0, -3, -2, 3, 4, 6, 8]), 0.181818, rel_tol=0.001)
    assert math.isclose(zero_count([2, 1, 2, -1, -5, 6, 4, -3, -2, 3, 4, 6, 8]), 0.00, rel_tol=0.001)
    assert math.isclose(zero_count([2, 4, -6, -9, 11, -12, 14, -5, 17]), 0.00, rel_tol=0.001)
    print("All test cases passed!")

check_solution()
