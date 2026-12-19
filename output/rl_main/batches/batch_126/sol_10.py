def max_sum(arr):
    n = len(arr)
    dp_up = [0] * n
    dp_down = [0] * n
    
    # Fill dp_up array
    for i in range(n):
        max_val = 0
        for j in range(i):
            if arr[j] < arr[i]:
                max_val = max(max_val, dp_up[j])
        dp_up[i] = max_val + arr[i]
    
    # Fill dp_down array
    for i in range(n-1, -1, -1):
        max_val = 0
        for j in range(i+1, n):
            if arr[j] < arr[i]:
                max_val = max(max_val, dp_down[j])
        dp_down[i] = max_val + arr[i]
    
    # Find the maximum sum of bitonic subsequence
    max_sum = 0
    for i in range(n):
        max_sum = max(max_sum, dp_up[i] + dp_down[i] - arr[i])
    
    return max_sum
