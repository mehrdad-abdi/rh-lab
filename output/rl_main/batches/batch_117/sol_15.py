def max_sum(nums):
    n = len(nums)
    max_sum_inc = [nums[i] for i in range(n)]
    max_sum_dec = [nums[i] for i in range(n)]
    
    # Calculate maximum sum of increasing subsequences
    for i in range(1, n):
        for j in range(i):
            if nums[i] > nums[j]:
                max_sum_inc[i] = max(max_sum_inc[i], max_sum_inc[j] + nums[i])
    
    # Calculate maximum sum of decreasing subsequences
    for i in range(n-2, -1, -1):
        for j in range(i+1, n):
            if nums[i] > nums[j]:
                max_sum_dec[i] = max(max_sum_dec[i], max_sum_dec[j] + nums[i])
    
    # Calculate the maximum sum of bitonic subsequences
    max_bitonic = 0
    for i in range(n):
        max_bitonic = max(max_bitonic, max_sum_inc[i] + max_sum_dec[i] - nums[i])
    
    return max_bitonic
