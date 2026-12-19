def max_sum(arr):
    n = len(arr)
    if n == 0:
        return 0

    # Initialize the maximum sum array and the maximum increasing array
    max_sum_arr = [0] * n
    max_increasing_arr = [0] * n

    # Calculate the maximum sum array
    max_sum_arr[0] = arr[0]
    for i in range(1, n):
        max_sum_arr[i] = max(max_sum_arr[i-1] + arr[i], arr[i])

    # Calculate the maximum increasing array
    max_increasing_arr[n-1] = arr[n-1]
    for i in range(n-2, -1, -1):
        max_increasing_arr[i] = max(max_increasing_arr[i+1] + arr[i], arr[i])

    # Calculate the maximum sum bitonic subsequence
    max_sum_bitonic = 0
    for i in range(n):
        max_sum_bitonic = max(max_sum_bitonic, max_sum_arr[i] + max_increasing_arr[i])

    return max_sum_bitonic
