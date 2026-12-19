def max_sum(arr):
    n = len(arr)
    dp_up = [arr[i] for i in range(n)]
    dp_down = [arr[i] for i in range(n)]
    
    # Calculate maximum sum of increasing subsequence
    for i in range(1, n):
        for j in range(i):
            if arr[j] < arr[i] and dp_up[i] < dp_up[j] + arr[i]:
                dp_up[i] = dp_up[j] + arr[i]
    
    # Calculate maximum sum of decreasing subsequence
    for i in range(n - 2, -1, -1):
        for j in range(i + 1, n):
            if arr[j] < arr[i] and dp_down[i] < dp_down[j] + arr[i]:
                dp_down[i] = dp_down[j] + arr[i]
    
    # Find the maximum sum of bitonic subsequence
    max_sum_bitonic = 0
    for i in range(n):
        max_sum_bitonic = max(max_sum_bitonic, dp_up[i] + dp_down[i] - arr[i])
    
    return max_sum_bitonic
