from typing import List

def max_sum(nums: List[int]) -> int:
    n = len(nums)
    dp_increasing = [nums[i] for i in range(n)]
    dp_decreasing = [nums[i] for i in range(n)]
    
    for i in range(1, n):
        for j in range(i):
            if nums[j] < nums[i] and dp_increasing[i] < dp_increasing[j] + nums[i]:
                dp_increasing[i] = dp_increasing[j] + nums[i]
    
    for i in range(n - 2, -1, -1):
        for j in range(i + 1, n):
            if nums[j] < nums[i] and dp_decreasing[i] < dp_decreasing[j] + nums[i]:
                dp_decreasing[i] = dp_decreasing[j] + nums[i]
    
    max_sum = 0
    for i in range(n):
        max_sum = max(max_sum, dp_increasing[i] + dp_decreasing[i] - nums[i])
    
    return max_sum

# Check function with provided data points
def check_solution():
    assert max_sum([1, 15, 51, 45, 33, 100, 12, 18, 9]) == 194
    assert max_sum([80, 60, 30, 40, 20, 10]) == 210
    assert max_sum([2, 3, 14, 16, 21, 23, 29, 30]) == 138
    print("All tests passed!")

check_solution()
