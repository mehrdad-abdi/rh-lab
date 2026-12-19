def max_sub_array_sum_repeated(nums, k, n):
    max_sum = current_sum = 0
    for num in nums * k:
        current_sum += num
        max_sum = max(max_sum, current_sum)
        if current_sum < 0:
            current_sum = 0
    return max_sum
