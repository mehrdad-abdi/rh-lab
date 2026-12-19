def max_sum(nums):
    n = len(nums)
    inc = [nums[i] for i in range(n)]
    dec = [nums[i] for i in range(n)]
    
    # Compute the maximum sum of increasing subsequences
    for i in range(1, n):
        for j in range(i):
            if nums[i] > nums[j] and inc[i] < inc[j] + nums[i]:
                inc[i] = inc[j] + nums[i]
    
    # Compute the maximum sum of decreasing subsequences
    for i in range(n-2, -1, -1):
        for j in range(i+1, n):
            if nums[i] > nums[j] and dec[i] < dec[j] + nums[i]:
                dec[i] = dec[j] + nums[i]
    
    # Find the maximum sum of bitonic subsequences
    max_sum_bitonic = 0
    for i in range(n):
        max_sum_bitonic = max(max_sum_bitonic, inc[i] + dec[i] - nums[i])
    
    return max_sum_bitonic

# Test cases
assert max_sum([1, 15, 51, 45, 33, 100, 12, 18, 9]) == 194
assert max_sum([80, 60, 30, 40, 20, 10]) == 210
assert max_sum([2, 3 ,14, 16, 21, 23, 29, 30]) == 138
