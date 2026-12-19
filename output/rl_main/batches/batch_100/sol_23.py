from math import fabs

def zero_count(arr):
    total_zeros = 0
    total_non_zeros = 0
    for num in arr:
        if num == 0:
            total_zeros += 1
        else:
            total_non_zeros += 1
    if total_non_zeros == 0:
        return 0.0  # Avoid division by zero
    return total_zeros / total_non_zeros
