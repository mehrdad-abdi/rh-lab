import numpy as np

def max_sub_array_sum_repeated(arr, n, k):
    arr = np.tile(arr, k)
    current_max = global_max = arr[0]
    for num in arr[1:]:
        current_max = max(num, current_max + num)
        global_max = max(global_max, current_max)
    return global_max
