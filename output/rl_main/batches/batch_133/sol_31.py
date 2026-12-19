import numpy as np

def zero_count(arr):
    zeros = np.count_nonzero(arr == 0)
    non_zeros = np.count_nonzero(arr != 0)
    return zeros / non_zeros if non_zeros != 0 else 0
