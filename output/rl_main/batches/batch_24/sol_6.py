import math

def zero_count(arr):
    non_zero_count = sum(1 for num in arr if num != 0)
    zero_count = sum(1 for num in arr if num == 0)
    if non_zero_count == 0:
        return 0
    else:
        return zero_count / non_zero_count
