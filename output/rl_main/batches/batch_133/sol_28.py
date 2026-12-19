import math

def zero_count(arr):
    total_zeros = sum(1 for num in arr if num == 0)
    total_non_zeroes = sum(1 for num in arr if num != 0)
    if total_non_zeroes == 0:
        return 0
    return total_zeros / total_non_zeroes
