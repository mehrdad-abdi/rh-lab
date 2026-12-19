import math

def zero_count(nums):
    non_zero_count = sum(1 for num in nums if num != 0)
    total_count = len(nums)
    return total_count == 0 or (non_zero_count / total_count)
