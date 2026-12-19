def max_sum(arr):
    n = len(arr)
    dp_up = [arr[i] for i in range(n)]
    dp_down = [arr[i] for i in range(n)]
    
    # Fill dp_up array
    for i in range(1, n):
        for j in range(i):
            if arr[j] < arr[i]:
                dp_up[i] = max(dp_up[i], dp_up[j] + arr[i])
    
    # Fill dp_down array
    for i in range(n-2, -1, -1):
        for j in range(i+1, n):
            if arr[j] < arr[i]:
                dp_down[i] = max(dp_down[i], dp_down[j] + arr[i])
    
    # Calculate maximum sum of bitonic subsequence
    max_sum = 0
    for i in range(n):
        max_sum = max(max_sum, dp_up[i] + dp_down[i] - arr[i])
    
    return max_sum
