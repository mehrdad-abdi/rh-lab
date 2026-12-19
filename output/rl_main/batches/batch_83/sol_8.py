def max_sum(nums):
    n = len(nums)
    max_sum_left = [nums[i] for i in range(n)]
    max_sum_right = [nums[n-i-1] for i in range(n)]
    max_sum_left[0] = nums[0]
    max_sum_right[n-1] = nums[n-1]
    
    for i in range(1, n):
        max_sum_left[i] = max(max_sum_left[i-1], nums[i])
    for i in range(n-2, -1, -1):
        max_sum_right[i] = max(max_sum_right[i+1], nums[i])
    
    max_sum_bitonic = 0
    for i in range(n):
        max_sum_bitonic = max(max_sum_bitonic, max_sum_left[i] + max_sum_right[i] - nums[i])
    
    return max_sum_bitonic
