def max_sub_array_sum_repeated(arr, n, k):
    max_so_far = float('-inf')
    current_max = 0
    
    for i in range(n * k):
        current_max += arr[i % n]
        max_so_far = max(max_so_far, current_max)
        if current_max < 0:
            current_max = 0
    
    return max_so_far
