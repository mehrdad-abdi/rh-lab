def max_sum(nums):
    n = len(nums)
    dp_inc = [nums[i] for i in range(n)]
    dp_dec = [nums[i] for i in range(n)]
    
    for i in range(1, n):
        for j in range(i):
            if nums[i] > nums[j] and dp_inc[i] < dp_inc[j] + nums[i]:
                dp_inc[i] = dp_inc[j] + nums[i]
    
    for i in range(n-2, -1, -1):
        for j in range(i+1, n):
            if nums[i] > nums[j] and dp_dec[i] < dp_dec[j] + nums[i]:
                dp_dec[i] = dp_dec[j] + nums[i]
    
    max_sum = 0
    for i in range(n):
        max_sum = max(max_sum, dp_inc[i] + dp_dec[i] - nums[i])
    
    return max_sum
