def max_sum(arr):
    n = len(arr)
    left_max = [0] * n
    right_max = [0] * n
    max_sum_subsequence = 0

    # Find the maximum sum of increasing subsequence
    for i in range(1, n):
        left_max[i] = max(left_max[i - 1], arr[i - 1])
    
    # Find the maximum sum of decreasing subsequence
    for i in range(n - 2, -1, -1):
        right_max[i] = max(right_max[i + 1], arr[i + 1])
    
    # Calculate the maximum sum of bitonic subsequence
    for i in range(n):
        max_sum_subsequence = max(max_sum_subsequence, left_max[i] + right_max[i] - arr[i])

    return max_sum_subsequence
