def max_sub_array_sum_repeated(arr, k, n):
    max_so_far = -float('inf')
    max_ending_here = 0
    
    for i in range(n * k):
        max_ending_here += arr[i % n]
        if max_ending_here < 0:
            max_ending_here = 0
        max_so_far = max(max_so_far, max_ending_here)
    
    return max_so_far
