def max_sum(nums):
    n = len(nums)
    if n == 0:
        return 0
    
    # Initialize dp arrays
    inc = [nums[i] for i in range(n)]
    dec = [nums[i] for i in range(n)]
    
    # Calculate max increasing sum
    for i in range(1, n):
        for j in range(i):
            if nums[i] > nums[j] and inc[i] < inc[j] + nums[i]:
                inc[i] = inc[j] + nums[i]
    
    # Calculate max decreasing sum
    for i in range(n - 2, -1, -1):
        for j in range(i + 1, n):
            if nums[i] > nums[j] and dec[i] < dec[j] + nums[i]:
                dec[i] = dec[j] + nums[i]
    
    # Calculate max bitonic sum
    max_sum = 0
    for i in range(n):
        max_sum = max(max_sum, inc[i] + dec[i] - nums[i])
    
    return max_sum
