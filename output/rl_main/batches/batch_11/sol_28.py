import math

def zero_count(nums):
    return len([num for num in nums if num == 0]) / len(nums)
