from typing import List

def max_sum(nums: List[int]) -> int:
    increasing = [0] * len(nums)
    decreasing = [0] * len(nums)
    increasing[0] = nums[0]
    decreasing[-1] = nums[-1]
    
    for i in range(1, len(nums)):
        increasing[i] = max(nums[i], increasing[i - 1] + nums[i])
    for i in range(len(nums) - 2, -1, -1):
        decreasing[i] = max(nums[i], decreasing[i + 1] + nums[i])
    
    result = 0
    for i in range(len(nums)):
        result = max(result, increasing[i] + decreasing[i] - nums[i])
    
    return result
