def max_sub_array_sum_repeated(nums, repeat_count, k):
    total_sum = sum(nums)
    if total_sum == 0:
        return 0
    max_sum = float('-inf')
    current_sum = 0
    for _ in range(repeat_count):
        for num in nums:
            current_sum += num
            max_sum = max(max_sum, current_sum)
            if current_sum < 0:
                current_sum = 0
    return max_sum
