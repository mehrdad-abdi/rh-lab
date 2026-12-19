import numpy as np

def zero_count(nums):
    non_zero_count = np.count_nonzero(nums)
    zero_count = len(nums) - non_zero_count
    return zero_count / non_zero_count
