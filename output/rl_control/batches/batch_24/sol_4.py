def zero_count(numbers):
    """
    This function takes a list of integers and returns the ratio of zeroes to non-zero integers.
    """
    non_zero_count = sum(1 for num in numbers if num != 0)
    total_count = len(numbers)
    ratio = non_zero_count / total_count if total_count != 0 else 0
    return ratio

# Check function to verify the correctness of the solution
def check_solution():
    assert math.isclose(zero_count([0, 1, 2, -1, -5, 6, 0, -3, -2, 3, 4, 6, 8]), 0.181818, rel_tol=0.001)
    assert math.isclose(zero_count([2, 1, 2, -1, -5, 6, 4, -3, -2, 3, 4, 6, 8]), 0.00, rel_tol=0.001)
    assert math.isclose(zero_count([2, 4, -6, -9, 11, -12, 14, -5, 17]), 0.00, rel_tol=0.001)

# Run the check function
check_solution()
