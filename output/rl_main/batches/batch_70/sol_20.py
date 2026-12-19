import numpy as np

def max_sum(arr):
    n = len(arr)
    dp_increasing = np.zeros(n, dtype=int)
    dp_decreasing = np.zeros(n, dtype=int)
    max_sum = 0

    for i in range(n):
        dp_increasing[i] = arr[i]
        for j in range(i):
            if arr[j] < arr[i]:
                dp_increasing[i] = max(dp_increasing[i], dp_increasing[j] + arr[i])
        max_sum = max(max_sum, dp_increasing[i])

    for i in range(n-1, -1, -1):
        dp_decreasing[i] = arr[i]
        for j in range(i+1, n):
            if arr[j] < arr[i]:
                dp_decreasing[i] = max(dp_decreasing[i], dp_decreasing[j] + arr[i])
        max_sum = max(max_sum, dp_decreasing[i])

    return max_sum
