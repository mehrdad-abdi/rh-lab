def max_sum(arr):
    n = len(arr)
    if n == 0:
        return 0

    # Initialize the maximum sum arrays for increasing and decreasing subarrays
    inc_sum = [0] * n
    dec_sum = [0] * n

    # Compute the maximum sum of increasing subarrays
    inc_sum[0] = arr[0]
    for i in range(1, n):
        inc_sum[i] = max(arr[i], inc_sum[i - 1] + arr[i])

    # Compute the maximum sum of decreasing subarrays
    dec_sum[n - 1] = arr[n - 1]
    for i in range(n - 2, -1, -1):
        dec_sum[i] = max(arr[i], dec_sum[i + 1] + arr[i])

    # Compute the maximum sum of bitonic subarrays
    max_bitonic_sum = 0
    for i in range(n):
        max_bitonic_sum = max(max_bitonic_sum, inc_sum[i] + dec_sum[i] - arr[i])

    return max_bitonic_sum

# Test cases
assert max_sum([1, 15, 51, 45, 33, 100, 12, 18, 9]) == 194
assert max_sum([80, 60, 30, 40, 20, 10]) == 210
assert max_sum([2, 3 ,14, 16, 21, 23, 29, 30]) == 138
