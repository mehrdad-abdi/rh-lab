def max_sum(nums):
    n = len(nums)
    dp_up = [nums[i] for i in range(n)]
    dp_down = [nums[i] for i in range(n)]
    
    for i in range(1, n):
        for j in range(i):
            if nums[i] > nums[j] and dp_up[i] < dp_up[j] + nums[i]:
                dp_up[i] = dp_up[j] + nums[i]
    
    for i in range(n - 2, -1, -1):
        for j in range(i + 1, n):
            if nums[i] > nums[j] and dp_down[i] < dp_down[j] + nums[i]:
                dp_down[i] = dp_down[j] + nums[i]
    
    max_sum = 0
    for i in range(n):
        max_sum = max(max_sum, dp_up[i] + dp_down[i] - nums[i])
    
    return max_sum
