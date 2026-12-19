def max_sum(arr):
    n = len(arr)
    dp_increasing = [0] * n
    dp_decreasing = [0] * n
    
    # Calculate the maximum sum of increasing subsequences
    for i in range(n):
        dp_increasing[i] = arr[i]
        for j in range(i):
            if arr[i] > arr[j]:
                dp_increasing[i] = max(dp_increasing[i], dp_increasing[j] + arr[i])
    
    # Calculate the maximum sum of decreasing subsequences
    for i in range(n - 1, -1, -1):
        dp_decreasing[i] = arr[i]
        for j in range(i + 1, n):
            if arr[i] > arr[j]:
                dp_decreasing[i] = max(dp_decreasing[i], dp_decreasing[j] + arr[i])
    
    # Find the maximum sum of bitonic subsequences
    max_sum_bitonic = 0
    for i in range(n):
        max_sum_bitonic = max(max_sum_bitonic, dp_increasing[i] + dp_decreasing[i] - arr[i])
    
    return max_sum_bitonic
