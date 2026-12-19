import math

def zero_count(arr):
    non_zero_count = 0
    zero_count = 0
    for num in arr:
        if num != 0:
            non_zero_count += 1
        else:
            zero_count += 1
    return zero_count / non_zero_count if non_zero_count != 0 else 0
