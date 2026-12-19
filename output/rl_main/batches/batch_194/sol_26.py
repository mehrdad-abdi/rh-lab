def max_sub_array_sum_repeated(nums, n, k):
    max_sum = float('-inf')
    current_sum = 0
    
    for _ in range(k):
        for num in nums:
            current_sum += num
            max_sum = max(max_sum, current_sum)
            if current_sum < 0:
                current_sum = 0
    
    return max_sum
