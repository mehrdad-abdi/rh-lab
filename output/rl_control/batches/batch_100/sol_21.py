import math

def zero_count(nums):
    total_zeros = 0
    total_non_zeros = 0
    for num in nums:
        if num == 0:
            total_zeros += 1
        else:
            total_non_zeros += 1
    if total_non_zeros == 0:
        return 0.0  # To avoid division by zero
    return total_zeros / total_non_zeros

# Check function with provided data points
assert math.isclose(zero_count([0, 1, 2, -1, -5, 6, 0, -3, -2, 3, 4, 6, 8]), 0.181818, rel_tol=0.001)
assert math.isclose(zero_count([2, 1, 2, -1, -5, 6, 4, -3, -2, 3, 4, 6, 8]), 0.00, rel_tol=0.001)
assert math.isclose(zero_count([2, 4, -6, -9, 11, -12, 14, -5, 17]), 0.00, rel_tol=0.001)
