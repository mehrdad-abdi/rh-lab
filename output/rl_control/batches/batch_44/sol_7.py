def max_sub_array_sum_repeated(arr, k, n):
    max_current = arr[0]
    max_global = arr[0]
    
    for i in range(1, n * k):
        max_current = max(arr[i % n], max_current + arr[i % n])
        max_global = max(max_global, max_current)
    
    return max_global
