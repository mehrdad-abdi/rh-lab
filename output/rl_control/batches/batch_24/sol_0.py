from typing import List

def zero_count(nums: List[int]) -> float:
    zero_count = sum(1 for num in nums if num == 0)
    non_zero_count = sum(1 for num in nums if num != 0)
    if non_zero_count == 0:
        return 0.0  # Avoid division by zero
    return zero_count / non_zero_count
