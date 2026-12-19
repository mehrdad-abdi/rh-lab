def max_sub_array_sum_repeated(nums, n, k):
    max_sum = float('-inf')
    for i in range(len(nums)):
        temp_sum = sum(nums[i:] * (k - 1) + nums[:i] * (n - (k - 1)))
        max_sum = max(max_sum, temp_sum)
    return max_sum

# Check function with provided data points
assert max_sub_array_sum_repeated([10, 20, -30, -1], 4, 3) == 30
assert max_sub_array_sum_repeated([-1, 10, 20], 3, 2) == 59
assert max_sub_array_sum_repeated([-1, -2, -3], 3, 3) == -1
