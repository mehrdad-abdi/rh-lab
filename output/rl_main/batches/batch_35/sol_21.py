import numpy as np

def max_sum(arr):
    n = len(arr)
    increasing = np.zeros(n)
    decreasing = np.zeros(n)
    max_sum = 0

    for i in range(n):
        increasing[i] = max(arr[i], increasing[i-1] + arr[i])
        decreasing[i] = max(arr[i], decreasing[i-1] + arr[i])

    for i in range(n):
        max_sum = max(max_sum, increasing[i] + decreasing[i] - arr[i])

    return max_sum
