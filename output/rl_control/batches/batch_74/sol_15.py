import math

def zero_count(arr):
    count_zeroes = sum(1 for num in arr if num == 0)
    count_non_zeroes = sum(1 for num in arr if num != 0)
    return count_zeroes / count_non_zeroes if count_non_zeroes != 0 else 0
