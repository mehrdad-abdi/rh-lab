from typing import List

def max_sum(nums: List[int]) -> int:
    n = len(nums)
    increasing = [nums[i] for i in range(n)]
    decreasing = [nums[i] for i in range(n)]
    
    for i in range(1, n):
        for j in range(i):
            if nums[i] > nums[j]:
                increasing[i] = max(increasing[i], increasing[j] + nums[i])
    
    for i in range(n - 2, -1, -1):
        for j in range(i + 1):
            if nums[i] > nums[j]:
                decreasing[i] = max(decreasing[i], decreasing[j] + nums[i])
    
    max_sum = 0
    for i in range(n):
        max_sum = max(max_sum, increasing[i] + decreasing[i] - nums[i])
    
    return max_sum
