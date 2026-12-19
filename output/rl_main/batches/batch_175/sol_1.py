import math

def zero_count(arr):
    zero_count = 0
    non_zero_count = 0
    for num in arr:
        if num == 0:
            zero_count += 1
        else:
            non_zero_count += 1
    if non_zero_count == 0:
        return 0.0  # Avoid division by zero if all elements are zero
    return zero_count / non_zero_count
