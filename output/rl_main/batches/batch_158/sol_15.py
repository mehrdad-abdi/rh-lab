def max_sub_array_sum_repeated(nums, n, k):
    max_sum = float('-inf')
    current_sum = 0
    for num in nums * k:
        current_sum = max(num, current_sum + num)
        max_sum = max(max_sum, current_sum)
    return max_sum
