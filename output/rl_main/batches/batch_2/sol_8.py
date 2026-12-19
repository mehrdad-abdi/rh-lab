import numpy as np

def zero_count(arr):
    return np.mean(np.isclose(arr, 0))
