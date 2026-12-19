def max_sum(nums):
    n = len(nums)
    increasing = [0] * n
    decreasing = [0] * n
    
    # Compute increasing subsequence lengths
    for i in range(1, n):
        for j in range(i):
            if nums[i] > nums[j]:
                increasing[i] = max(increasing[i], increasing[j] + 1)
    
    # Compute decreasing subsequence lengths
    for i in range(n - 2, -1, -1):
        for j in range(i + 1, n):
            if nums[i] > nums[j]:
                decreasing[i] = max(decreasing[i], decreasing[j] + 1)
    
    # Compute maximum sum of bitonic subsequence
    max_sum = 0
    for i in range(n):
        max_sum = max(max_sum, increasing[i] + decreasing[i] - 1)
    
    return max_sum
