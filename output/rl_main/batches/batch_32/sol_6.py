import numpy as np

def max_sub_array_sum_repeated(arr, k, n):
    # Repeat the array k times
    repeated_arr = np.tile(arr, k)
    
    # Find the maximum sum of the repeated array
    max_sum = np.max(np.cumsum(repeated_arr))
    
    return max_sum
