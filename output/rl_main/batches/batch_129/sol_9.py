def max_sub_array_sum_repeated(nums, n, k):
    max_sum = float('-inf')
    current_sum = 0
    for i in range(n * k):
        current_sum += nums[i % n]
        if current_sum > max_sum:
            max_sum = current_sum
        if current_sum < 0:
            current_sum = 0
    return max_sum
