import numpy as np

def max_sum(arr):
    n = len(arr)
    max_right = np.zeros(n)
    max_left = np.zeros(n)
    max_sum = 0

    # Build max_right array
    for i in range(n-1, -1, -1):
        max_right[i] = 0
        for j in range(i+1, n):
            if arr[j] > arr[i] and max_right[j] > max_right[i]:
                max_right[i] = max_right[j]
        max_right[i] += arr[i]

    # Build max_left array
    for i in range(1, n):
        max_left[i] = 0
        for j in range(i):
            if arr[j] < arr[i] and max_left[j] > max_left[i]:
                max_left[i] = max_left[j]
        max_left[i] += arr[i]

    # Calculate max_sum
    for i in range(n):
        max_sum = max(max_sum, max_left[i] + max_right[i] - arr[i])

    return max_sum
