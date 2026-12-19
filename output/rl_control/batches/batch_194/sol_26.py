def max_sub_array_sum_repeated(arr, k, times):
    max_sum = float('-inf')
    current_sum = 0
    
    for _ in range(times):
        for num in arr:
            current_sum += num
            max_sum = max(max_sum, current_sum)
            if current_sum < 0:
                current_sum = 0
    
    return max_sum
