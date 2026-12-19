import math

def zero_count(arr):
    zeroes = arr.count(0)
    non_zeroes = sum(1 for num in arr if num != 0)
    return zeroes / non_zeroes if non_zeroes != 0 else 0
