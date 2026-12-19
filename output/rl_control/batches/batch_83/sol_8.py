def max_sum(nums):
    n = len(nums)
    max_sum_left = [nums[i] for i in range(n)]
    max_sum_right = [nums[n-1-i] for i in range(n)]
    
    for i in range(1, n):
        for j in range(i):
            max_sum_left[i] = max(max_sum_left[i], max_sum_left[j] + nums[i])
    
    for i in range(n-2, -1, -1):
        for j in range(i+1, n):
            max_sum_right[i] = max(max_sum_right[i], max_sum_right[j] + nums[i])
    
    max_bitonic_sum = 0
    for i in range(n):
        max_bitonic_sum = max(max_bitonic_sum, max_sum_left[i] + max_sum_right[i] - nums[i])
    
    return max_bitonic_sum

# Check function
assert max_sum([1, 15, 51, 45, 33, 100, 12, 18, 9]) == 194
assert max_sum([80, 60, 30, 40, 20, 10]) == 210
assert max_sum([2, 3, 14, 16, 21, 23, 29, 30]) == 138
