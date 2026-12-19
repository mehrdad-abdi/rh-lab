import math

def zero_count(arr):
    non_zero_count = sum(1 for x in arr if x != 0)
    zero_count = len(arr) - non_zero_count
    if non_zero_count == 0:
        return 0
    return zero_count / non_zero_count
