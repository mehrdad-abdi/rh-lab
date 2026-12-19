import numpy as np

def zero_count(arr):
    return arr[arr == 0].size / len(arr)
