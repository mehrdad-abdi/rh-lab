def max_sum(arr):
    n = len(arr)
    max_increasing = [0] * n
    max_decreasing = [0] * n
    
    # Fill max_increasing table
    for i in range(n):
        max_increasing[i] = arr[i]
        for j in range(i):
            if arr[i] > arr[j] and max_increasing[i] < max_increasing[j] + arr[i]:
                max_increasing[i] = max_increasing[j] + arr[i]
    
    # Fill max_decreasing table
    for i in range(n - 1, -1, -1):
        max_decreasing[i] = arr[i]
        for j in range(i + 1, n):
            if arr[i] > arr[j] and max_decreasing[i] < max_decreasing[j] + arr[i]:
                max_decreasing[i] = max_decreasing[j] + arr[i]
    
    # Find the maximum sum of bitonic subsequence
    max_sum = 0
    for i in range(n):
        max_sum = max(max_sum, max_increasing[i] + max_decreasing[i] - arr[i])
    
    return max_sum
