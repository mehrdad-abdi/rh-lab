def max_sum(arr):
    n = len(arr)
    dp_up = [0] * n
    dp_down = [0] * n
    
    # Fill dp_up array
    for i in range(n):
        dp_up[i] = arr[i]
        for j in range(i):
            if arr[i] > arr[j]:
                dp_up[i] = max(dp_up[i], dp_up[j] + arr[i])
    
    # Fill dp_down array
    for i in range(n-1, -1, -1):
        dp_down[i] = arr[i]
        for j in range(i+1, n):
            if arr[i] > arr[j]:
                dp_down[i] = max(dp_down[i], dp_down[j] + arr[i])
    
    # Find the maximum sum of a bitonic subsequence
    max_sum_bitonic = 0
    for i in range(n):
        max_sum_bitonic = max(max_sum_bitonic, dp_up[i] + dp_down[i] - arr[i])
    
    return max_sum_bitonic
