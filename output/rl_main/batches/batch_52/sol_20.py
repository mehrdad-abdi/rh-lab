import numpy as np

def max_sub_array_sum_repeated(arr, n, k):
    max_sum = -np.inf
    for i in range(len(arr)):
        current_sum = arr[i]
        for j in range(1, k):
            current_sum += arr[i]
            max_sum = max(max_sum, current_sum)
    return max_sum
