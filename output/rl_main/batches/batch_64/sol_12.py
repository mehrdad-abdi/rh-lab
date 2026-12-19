def max_sub_array_sum_repeated(nums, repeat_count, k):
    total_sum = sum(nums) * repeat_count
    for i in range(len(nums)):
        current_sum = 0
        for j in range(repeat_count):
            current_sum += nums[i]
            if current_sum > total_sum:
                total_sum = current_sum
    return total_sum
