def max_sum(nums):
    n = len(nums)
    dp = [num for num in nums]
    max_ending_here = 0
    max_so_far = 0
    
    for i in range(1, n):
        max_ending_here = max(dp[i], dp[i] + max_ending_here)
        max_so_far = max(max_so_far, max_ending_here)
    
    dp = [num for num in nums[::-1]]
    max_ending_here = 0
    max_so_far = 0
    
    for i in range(n-2, -1, -1):
        max_ending_here = max(dp[i], dp[i] + max_ending_here)
        max_so_far = max(max_so_far, max_ending_here)
    
    for i in range(n):
        dp[i] += max_so_far
    
    return max(dp)
