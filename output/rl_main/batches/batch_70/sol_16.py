def max_sum(nums):
    n = len(nums)
    left_max = [0] * n
    right_max = [0] * n
    max_sum = 0
    
    # Calculate left maximums
    for i in range(n):
        left_max[i] = nums[i]
        for j in range(i):
            if nums[j] > nums[i]:
                left_max[i] = max(left_max[i], left_max[j] + nums[i])
    
    # Calculate right maximums
    for i in range(n-1, -1, -1):
        right_max[i] = nums[i]
        for j in range(i+1, n):
            if nums[j] > nums[i]:
                right_max[i] = max(right_max[i], right_max[j] + nums[i])
    
    # Calculate maximum sum of bitonic subsequences
    for i in range(n):
        max_sum = max(max_sum, left_max[i] + right_max[i] - nums[i])
    
    return max_sum
