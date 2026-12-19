def max_sub_array_sum_repeated(arr, k, repeat):
    max_sum = float('-inf')
    current_sum = 0
    
    for i in range(repeat * len(arr)):
        current_sum += arr[i % len(arr)]
        if current_sum > max_sum:
            max_sum = current_sum
    
    return max_sum
