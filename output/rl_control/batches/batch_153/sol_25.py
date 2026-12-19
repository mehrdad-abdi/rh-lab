def max_sum(nums):
    n = len(nums)
    if n == 0:
        return 0
    
    # Initialize the DP arrays for increasing and decreasing subsequences
    increasing = [nums[i] for i in range(n)]
    decreasing = [nums[i] for i in range(n)]
    
    # Fill the increasing DP array
    for i in range(1, n):
        for j in range(i):
            if nums[i] > nums[j] and increasing[i] < increasing[j] + nums[i]:
                increasing[i] = increasing[j] + nums[i]
    
    # Fill the decreasing DP array
    for i in range(n - 2, -1, -1):
        for j in range(i + 1, n):
            if nums[i] > nums[j] and decreasing[i] < decreasing[j] + nums[i]:
                decreasing[i] = decreasing[j] + nums[i]
    
    # Find the maximum sum of a bitonic subsequence
    max_sum = 0
    for i in range(n):
        max_sum = max(max_sum, increasing[i] + decreasing[i] - nums[i])
    
    return max_sum

# Check function with provided data points
assert max_sum([1, 15, 51, 45, 33, 100, 12, 18, 9]) == 194
assert max_sum([80, 60, 30, 40, 20, 10]) == 210
assert max_sum([2, 3, 14, 16, 21, 23, 29, 30]) == 138
