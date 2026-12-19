def max_sum(arr):
    n = len(arr)
    # Initialize the dp arrays for increasing and decreasing subsequences
    increasing = [1] * n
    decreasing = [1] * n
    max_sum = 0

    # Compute the increasing subsequences
    for i in range(1, n):
        for j in range(i):
            if arr[i] > arr[j]:
                increasing[i] = max(increasing[i], increasing[j] + 1)

    # Compute the decreasing subsequences
    for i in range(n - 2, -1, -1):
        for j in range(i + 1, n):
            if arr[i] > arr[j]:
                decreasing[i] = max(decreasing[i], decreasing[j] + 1)

    # Calculate the maximum sum of a bitonic subsequence
    for i in range(n):
        max_sum = max(max_sum, increasing[i] * decreasing[i])

    return max_sum
