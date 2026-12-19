def max_sum(arr):
    n = len(arr)
    max_increasing = [arr[i] for i in range(n)]
    max_decreasing = [arr[i] for i in range(n)]
    max_sum_bitonic = 0
    
    # Calculate maximum sum of increasing subsequences
    for i in range(1, n):
        for j in range(i):
            if arr[i] > arr[j]:
                max_increasing[i] = max(max_increasing[i], max_increasing[j] + arr[i])
    
    # Calculate maximum sum of decreasing subsequences
    for i in range(n - 2, -1, -1):
        for j in range(i + 1, n):
            if arr[i] > arr[j]:
                max_decreasing[i] = max(max_decreasing[i], max_decreasing[j] + arr[i])
    
    # Calculate maximum sum of bitonic subsequences
    for i in range(n):
        max_sum_bitonic = max(max_sum_bitonic, max_increasing[i] + max_decreasing[i] - arr[i])
    
    return max_sum_bitonic
