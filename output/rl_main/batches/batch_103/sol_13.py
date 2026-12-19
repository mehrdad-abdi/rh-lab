def max_sub_array_sum_repeated(nums, n, k):
    max_current = max_global = nums[0]
    for i in range(1, len(nums) * k):
        max_current = max(nums[i % n], max_current + nums[i % n])
        max_global = max(max_global, max_current)
    return max_global
