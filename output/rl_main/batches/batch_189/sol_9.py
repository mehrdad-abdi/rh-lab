import math

def zero_count(arr):
    zero_count = sum(1 for num in arr if num == 0)
    non_zero_count = sum(1 for num in arr if num != 0)
    if non_zero_count == 0:
        return 0.0
    return zero_count / non_zero_count
