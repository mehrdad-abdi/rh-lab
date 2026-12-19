import math

def zero_count(arr):
    zero_count = 0
    non_zero_count = 0
    for i in arr:
        if i == 0:
            zero_count += 1
        else:
            non_zero_count += 1
    if non_zero_count == 0:
        return 0
    else:
        return zero_count / non_zero_count
