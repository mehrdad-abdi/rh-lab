import numpy as np

def max_sum(arr):
    n = len(arr)
    increasing = np.zeros(n)
    decreasing = np.zeros(n)
    max_sum = 0

    for i in range(n):
        increasing[i] = max(0, increasing[i - 1] + arr[i] if arr[i] > arr[i - 1] else 0)
        decreasing[i] = max(0, decreasing[i - 1] + arr[i] if arr[i] < arr[i - 1] else 0)

    for i in range(n):
        max_sum = max(max_sum, increasing[i] + decreasing[i] - arr[i])

    return max_sum
