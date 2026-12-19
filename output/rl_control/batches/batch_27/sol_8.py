def max_sum(arr):
    n = len(arr)
    if n == 0:
        return 0
    if n == 1:
        return arr[0]

    # Initialize left max and right max arrays
    left_max = [0] * n
    right_max = [0] * n

    # Fill left_max array
    max_so_far = arr[0]
    for i in range(1, n):
        if arr[i] > max_so_far:
            max_so_far = arr[i]
        left_max[i] = max_so_far

    # Fill right_max array
    max_so_far = arr[-1]
    for i in range(n-2, -1, -1):
        if arr[i] > max_so_far:
            max_so_far = arr[i]
        right_max[i] = max_so_far

    # Calculate the maximum sum of a bitonic subsequence
    max_sum = 0
    for i in range(n):
        max_sum = max(max_sum, left_max[i] + right_max[i] - arr[i])

    return max_sum
