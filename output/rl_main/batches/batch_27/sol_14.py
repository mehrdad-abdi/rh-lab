def max_sum(arr):
    n = len(arr)
    dp_increasing = [arr[i] for i in range(n)]
    dp_decreasing = [arr[i] for i in range(n)]
    max_sum = 0
    
    # Fill dp_increasing array
    for i in range(1, n):
        for j in range(i):
            if arr[i] > arr[j]:
                dp_increasing[i] = max(dp_increasing[i], dp_increasing[j] + arr[i])
    
    # Fill dp_decreasing array
    for i in range(n-2, -1, -1):
        for j in range(i+1, n):
            if arr[i] > arr[j]:
                dp_decreasing[i] = max(dp_decreasing[i], dp_decreasing[j] + arr[i])
    
    # Calculate maximum sum of bitonic subsequence
    for i in range(n):
        max_sum = max(max_sum, dp_increasing[i] + dp_decreasing[i] - arr[i])
    
    return max_sum
