def max_sub_array_sum_repeated(nums, n, k):
    max_sum = float('-inf')
    for i in range(n * k):
        current_sum = 0
        for j in range(n):
            current_sum += nums[i % n]
            max_sum = max(max_sum, current_sum)
    return max_sum
