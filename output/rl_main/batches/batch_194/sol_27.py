def max_sub_array_sum_repeated(arr, n, k):
    current_max = max_global = arr[0]
    
    for i in range(1, n * k):
        current_max = max(arr[i % n], current_max + arr[i % n])
        max_global = max(max_global, current_max)
    
    return max_global
