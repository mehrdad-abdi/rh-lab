def max_sum(arr):
    n = len(arr)
    max_increasing = [0] * n
    max_decreasing = [0] * n
    
    # Fill max_increasing array
    for i in range(n):
        max_increasing[i] = arr[i]
        for j in range(i):
            if arr[j] < arr[i]:
                max_increasing[i] = max(max_increasing[i], max_increasing[j] + arr[i])
    
    # Fill max_decreasing array
    for i in range(n-1, -1, -1):
        max_decreasing[i] = arr[i]
        for j in range(i+1, n):
            if arr[j] < arr[i]:
                max_decreasing[i] = max(max_decreasing[i], max_decreasing[j] + arr[i])
    
    # Calculate the maximum sum of bitonic subsequence
    max_sum_bitonic = 0
    for i in range(n):
        max_sum_bitonic = max(max_sum_bitonic, max_increasing[i] + max_decreasing[i] - arr[i])
    
    return max_sum_bitonic
