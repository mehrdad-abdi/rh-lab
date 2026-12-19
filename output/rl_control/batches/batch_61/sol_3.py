from typing import List

def zero_count(nums: List[int]) -> float:
    zero_count = nums.count(0)
    total_count = len(nums)
    ratio = zero_count / total_count if total_count != 0 else 0
    return ratio
