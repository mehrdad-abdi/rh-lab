import math

def zero_count(numbers):
    non_zero_count = sum(1 for num in numbers if num != 0)
    zero_count = len(numbers) - non_zero_count
    ratio = zero_count / non_zero_count if non_zero_count != 0 else 0
    return ratio

# Test cases
assert math.isclose(zero_count([0, 1, 2, -1, -5, 6, 0, -3, -2, 3, 4, 6, 8]), 0.181818, rel_tol=0.001)
assert math.isclose(zero_count([2, 1, 2, -1, -5, 6, 4, -3, -2, 3, 4, 6, 8]), 0.00, rel_tol=0.001)
assert math.isclose(zero_count([2, 4, -6, -9, 11, -12, 14, -5, 17]), 0.00, rel_tol=0.001)
