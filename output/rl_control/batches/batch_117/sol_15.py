def max_sum(nums):
    n = len(nums)
    max_sum_left = [nums[i] for i in range(n)]
    max_sum_right = [nums[i] for i in range(n)]
    
    # Calculate maximum sum of increasing subsequences
    for i in range(1, n):
        for j in range(i):
            if nums[i] > nums[j] and max_sum_left[i] < max_sum_left[j] + nums[i]:
                max_sum_left[i] = max_sum_left[j] + nums[i]
    
    # Calculate maximum sum of decreasing subsequences
    for i in range(n - 2, -1, -1):
        for j in range(i + 1, n):
            if nums[i] > nums[j] and max_sum_right[i] < max_sum_right[j] + nums[i]:
                max_sum_right[i] = max_sum_right[j] + nums[i]
    
    max_sum_bitonic = 0
    for i in range(n):
        max_sum_bitonic = max(max_sum_bitonic, max_sum_left[i] + max_sum_right[i] - nums[i])
    
    return max_sum_bitonic

# Test cases
assert max_sum([1, 15, 51, 45, 33, 100, 12, 18, 9]) == 194
assert max_sum([80, 60, 30, 40, 20, 10]) == 210
assert max_sum([2, 3 ,14, 16, 21, 23, 29, 30]) == 138
