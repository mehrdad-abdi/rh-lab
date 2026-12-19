def max_sum(arr):
    n = len(arr)
    max_sum_arr = arr.copy()
    max_dec_sum_arr = arr.copy()
    
    # Calculate max sum of increasing subsequences
    for i in range(1, n):
        for j in range(i):
            if arr[i] > arr[j] and max_sum_arr[i] < max_sum_arr[j] + arr[i]:
                max_sum_arr[i] = max_sum_arr[j] + arr[i]
    
    # Calculate max sum of decreasing subsequences
    for i in range(n-2, -1, -1):
        for j in range(i+1, n):
            if arr[i] > arr[j] and max_dec_sum_arr[i] < max_dec_sum_arr[j] + arr[i]:
                max_dec_sum_arr[i] = max_dec_sum_arr[j] + arr[i]
    
    # Find the maximum sum of bitonic subsequences
    max_bitonic_sum = 0
    for i in range(n):
        max_bitonic_sum = max(max_bitonic_sum, max_sum_arr[i] + max_dec_sum_arr[i] - arr[i])
    
    return max_bitonic_sum
