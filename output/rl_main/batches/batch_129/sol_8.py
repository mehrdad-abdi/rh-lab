import numpy as np

def max_sub_array_sum_repeated(nums, n, k):
    repeated_nums = np.tile(nums, k)
    max_sum = float('-inf')
    current_sum = 0
    
    for num in repeated_nums:
        current_sum += num
        max_sum = max(max_sum, current_sum)
        if current_sum < 0:
            current_sum = 0
    
    return max_sum
