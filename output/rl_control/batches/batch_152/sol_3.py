import math

def zero_count(arr):
    count_zeroes = sum(1 for num in arr if num == 0)
    total_elements = len(arr)
    if total_elements == 0:
        return 0
    ratio_zeroes = count_zeroes / total_elements
    return ratio_zeroes

# Check function with provided data points
assert math.isclose(zero_count([0, 1, 2, -1, -5, 6, 0, -3, -2, 3, 4, 6, 8]), 0.181818, rel_tol=0.001)
assert math.isclose(zero_count([2, 1, 2, -1, -5, 6, 4, -3, -2, 3, 4, 6, 8]), 0.00, rel_tol=0.001)
assert math.isclose(zero_count([2, 4, -6, -9, 11, -12, 14, -5, 17]), 0.00, rel_tol=0.001)
