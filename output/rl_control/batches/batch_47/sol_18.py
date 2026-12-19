def max_sum(arr):
    n = len(arr)
    # Initialize the maximum increasing subsequence sum array
    inc = [arr[0]] * n
    # Initialize the maximum decreasing subsequence sum array
    dec = [arr[n-1]] * n

    # Build the increasing subsequence sum array
    for i in range(1, n):
        for j in range(i):
            if arr[i] > arr[j] and inc[i] < inc[j] + arr[i]:
                inc[i] = inc[j] + arr[i]

    # Build the decreasing subsequence sum array
    for i in range(n-2, -1, -1):
        for j in range(i+1, n):
            if arr[i] > arr[j] and dec[i] < dec[j] + arr[i]:
                dec[i] = dec[j] + arr[i]

    # Find the maximum sum of a bitonic subsequence
    max_sum_bitonic = 0
    for i in range(n):
        max_sum_bitonic = max(max_sum_bitonic, inc[i] + dec[i] - arr[i])

    return max_sum_bitonic
