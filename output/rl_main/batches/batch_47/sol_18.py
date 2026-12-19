import numpy as np

def max_sum(arr):
    n = len(arr)
    max_left = np.zeros(n)
    max_right = np.zeros(n)
    max_sequence = np.zeros(n)
    
    # Fill max_left array
    max_left[0] = arr[0]
    for i in range(1, n):
        max_left[i] = max(arr[i], max_left[i - 1] + arr[i])
    
    # Fill max_right array
    max_right[n - 1] = arr[n - 1]
    for i in range(n - 2, -1, -1):
        max_right[i] = max(arr[i], max_right[i + 1] + arr[i])
    
    # Fill max_sequence array
    for i in range(n):
        max_sequence[i] = max_left[i] + max_right[i] - arr[i]
    
    # Find the maximum value in max_sequence array
    max_sum = max(max_sequence)
    
    return max_sum
