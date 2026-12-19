def max_sum(arr):
    n = len(arr)
    dp_up = [0] * n
    dp_down = [0] * n
    max_sum = 0
    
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
    
    # Calculate the maximum sum of bitonic subsequence
    for i in range(n):
        max_sum = max(max_sum, dp_up[i] + dp_down[i] - arr[i])
    
    return max_sum
