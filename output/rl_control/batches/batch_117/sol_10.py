def max_sum(arr):
    n = len(arr)
    max_sum = [0] * n
    for i in range(n):
        max_sum[i] = arr[i]
        for j in range(i):
            if arr[j] < arr[i] and max_sum[i] < max_sum[j] + arr[i]:
                max_sum[i] = max_sum[j] + arr[i]
    
    max_sum_r = [0] * n
    for i in range(n - 1, -1, -1):
        max_sum_r[i] = arr[i]
        for j in range(i + 1, n):
            if arr[j] < arr[i] and max_sum_r[i] < max_sum_r[j] + arr[i]:
                max_sum_r[i] = max_sum_r[j] + arr[i]
    
    max_sum_bitonic = 0
    for i in range(n):
        max_sum_bitonic = max(max_sum_bitonic, max_sum[i] + max_sum_r[i] - arr[i])
    
    return max_sum_bitonic
