import bisect

def max_sum(nums):
    n = len(nums)
    dp_increasing = [0] * n
    dp_decreasing = [0] * n
    max_sum_bitonic = 0
    
    for i in range(n):
        # Fill dp_increasing table
        dp_increasing[i] = nums[i]
        for j in range(i):
            if nums[i] > nums[j]:
                dp_increasing[i] = max(dp_increasing[i], dp_increasing[j] + nums[i])
        
        # Fill dp_decreasing table
        dp_decreasing[i] = nums[i]
        for j in range(i):
            if nums[i] < nums[j]:
                dp_decreasing[i] = max(dp_decreasing[i], dp_decreasing[j] + nums[i])
    
    # Find the maximum sum of bitonic subsequence
    for i in range(n):
        max_sum_bitonic = max(max_sum_bitonic, dp_increasing[i] + dp_decreasing[i] - nums[i])
    
    return max_sum_bitonic
