from typing import List

def max_sub_array_sum_repeated(nums: List[int], n: int, k: int) -> int:
    max_sum = float('-inf')
    current_sum = 0
    for i in range(n * k):
        current_sum += nums[i % n]
        max_sum = max(max_sum, current_sum)
        if current_sum < 0:
            current_sum = 0
    return max_sum
