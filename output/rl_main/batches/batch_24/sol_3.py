import numpy as np

def zero_count(arr):
    return np.count_nonzero(arr == 0) / len(arr)
