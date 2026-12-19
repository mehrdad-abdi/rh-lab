def max_sub_array_sum_repeated(arr, k, n):
    max_sum = -float('inf')
    max_sum_here = 0
    total_sum = 0
    
    for i in range(n):
        total_sum += arr[i]
        max_sum_here += arr[i]
        
        if max_sum_here < 0:
            max_sum_here = 0
        
        max_sum = max(max_sum, max_sum_here)
    
    if k > 1:
        max_sum *= k
    else:
        max_sum = total_sum
    
    return max_sum
