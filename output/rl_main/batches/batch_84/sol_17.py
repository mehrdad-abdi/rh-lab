import numpy as np

def zero_count(arr):
    non_zero_count = len(arr) - arr.count(0)
    zero_ratio = non_zero_count / len(arr) if len(arr) != 0 else 0
    return zero_ratio
