def max_sum(nums):
    n = len(nums)
    increasing = [nums[i] for i in range(n)]
    decreasing = [nums[i] for i in range(n)]
    
    for i in range(1, n):
        increasing[i] = max(increasing[i-1], nums[i])
    
    for i in range(n-2, -1, -1):
        decreasing[i] = max(decreasing[i+1], nums[i])
    
    max_sum = 0
    for i in range(n):
        max_sum = max(max_sum, increasing[i] + decreasing[i] - nums[i])
    
    return max_sum

# Test cases
assert max_sum([1, 15, 51, 45, 33, 100, 12, 18, 9]) == 194
assert max_sum([80, 60, 30, 40, 20, 10]) == 210
assert max_sum([2, 3 ,14, 16, 21, 23, 29, 30]) == 138
