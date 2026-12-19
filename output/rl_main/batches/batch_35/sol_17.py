def max_sum(arr):
    n = len(arr)
    left = [0] * n
    right = [0] * n

    # Calculate maximum sum of increasing subsequence
    for i in range(n):
        max_sum = 0
        for j in range(i):
            if arr[i] > arr[j]:
                max_sum = max(max_sum, left[j] + arr[i])
        left[i] = max_sum

    # Calculate maximum sum of decreasing subsequence
    for i in range(n - 1, -1, -1):
        max_sum = 0
        for j in range(i + 1, n):
            if arr[i] > arr[j]:
                max_sum = max(max_sum, right[j] + arr[i])
        right[i] = max_sum

    # Calculate maximum sum of bitonic subsequence
    max_bitonic_sum = 0
    for i in range(n):
        max_bitonic_sum = max(max_bitonic_sum, left[i] + right[i] + arr[i])

    return max_bitonic_sum
