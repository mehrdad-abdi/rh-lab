import numpy as np

def zero_count(arr):
    non_zero_count = np.count_nonzero(arr)
    zero_count = len(arr) - non_zero_count
    return zero_count / non_zero_count if non_zero_count else 0
