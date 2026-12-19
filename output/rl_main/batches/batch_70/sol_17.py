import numpy as np

def max_sum(arr):
    n = len(arr)
    dp_up = np.zeros(n)
    dp_down = np.zeros(n)
    max_sum = float('-inf')
    
    # Fill dp_up table
    for i in range(n):
        dp_up[i] = arr[i]
        for j in range(i):
            if arr[i] > arr[j]:
                dp_up[i] = max(dp_up[i], dp_up[j] + arr[i])
        max_sum = max(max_sum, dp_up[i])
    
    # Fill dp_down table
    for i in range(n-1, -1, -1):
        dp_down[i] = arr[i]
        for j in range(i+1, n):
            if arr[i] > arr[j]:
                dp_down[i] = max(dp_down[i], dp_down[j] + arr[i])
        max_sum = max(max_sum, dp_down[i])
    
    # Find the maximum sum of bitonic subsequence
    for i in range(n):
        max_sum = max(max_sum, dp_up[i] + dp_down[i] - arr[i])
    
    return max_sum
