import numpy as np

def max_sub_array_sum_repeated(arr, n, k):
    arr = np.tile(arr, k)
    max_sum = float('-inf')
    current_sum = 0
    for num in arr:
        current_sum = max(num, current_sum + num)
        max_sum = max(max_sum, current_sum)
    return max_sum
