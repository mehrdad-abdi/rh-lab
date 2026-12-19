import math

def zero_count(nums):
    zero_count = 0
    non_zero_count = 0
    for num in nums:
        if num == 0:
            zero_count += 1
        else:
            non_zero_count += 1
    if non_zero_count == 0:
        return 0.0  # Avoid division by zero
    return zero_count / non_zero_count
