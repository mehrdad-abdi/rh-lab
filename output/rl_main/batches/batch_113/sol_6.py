import math

def zero_count(arr):
    total_zeroes = 0
    total_non_zeroes = 0
    for num in arr:
        if num == 0:
            total_zeroes += 1
        else:
            total_non_zeroes += 1
    if total_non_zeroes == 0:
        return 0.0
    return total_zeroes / total_non_zeroes
