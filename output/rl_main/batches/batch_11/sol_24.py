import math

def zero_count(arr):
    zero_count = arr.count(0)
    total_count = len(arr)
    return zero_count / total_count if total_count != 0 else 0
