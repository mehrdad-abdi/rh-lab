def max_sum(nums):
    n = len(nums)
    # Initialize dp arrays
    increasing = [1] * n
    decreasing = [1] * n
    
    # Build the increasing dp array
    for i in range(1, n):
        for j in range(i):
            if nums[i] > nums[j]:
                increasing[i] = max(increasing[i], increasing[j] + 1)
    
    # Build the decreasing dp array
    for i in range(n-2, -1, -1):
        for j in range(i+1, n):
            if nums[i] > nums[j]:
                decreasing[i] = max(decreasing[i], decreasing[j] + 1)
    
    # Calculate the maximum sum of a bitonic subsequence
    max_sum = 0
    for i in range(n):
        max_sum = max(max_sum, increasing[i] + decreasing[i] - 1)
    
    return max_sum
