def max_sub_array_sum_repeated(arr, n, k):
    max_so_far = arr[0]
    max_ending_here = arr[0]
    
    for i in range(1, n * k):
        max_ending_here = max(arr[i % n], max_ending_here + arr[i % n])
        max_so_far = max(max_so_far, max_ending_here)
    
    return max_so_far
