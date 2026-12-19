def max_sum(nums):
    n = len(nums)
    increasing = [nums[0]]
    decreasing = [nums[n-1]]
    
    for i in range(1, n):
        increasing.append(max(increasing[-1], nums[i]))
    for i in range(n-2, -1, -1):
        decreasing.append(max(decreasing[-1], nums[i]))
    
    max_sum = 0
    for i in range(n):
        max_sum = max(max_sum, increasing[i] + decreasing[i] - nums[i])
    
    return max_sum
