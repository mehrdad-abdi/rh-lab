import math

def zero_count(arr):
    count_zero = 0
    count_non_zero = 0
    for num in arr:
        if num == 0:
            count_zero += 1
        else:
            count_non_zero += 1
    if count_non_zero == 0:
        return 0
    return count_zero / count_non_zero
