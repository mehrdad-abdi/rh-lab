from typing import List

def max_sum(nums: List[int]) -> int:
    inc, dec, res = [0] * len(nums), [0] * len(nums), 0
    for i in range(len(nums)):
        inc[i] = max(inc[i-1] + 1 if i > 0 and nums[i] > nums[i-1] else 1, 1)
    for i in range(len(nums)-1, -1, -1):
        dec[i] = max(dec[i+1] + 1 if i < len(nums)-1 and nums[i] > nums[i+1] else 1, 1)
    for i in range(len(nums)):
        res = max(res, inc[i] + dec[i] - 1)
    return res
