def max_sum(arr):
    n = len(arr)
    left_sum = [0] * n
    right_sum = [0] * n

    # Calculate maximum sum of increasing subsequence
    for i in range(n):
        max_sum = 0
        for j in range(i):
            if arr[j] < arr[i] and left_sum[j] + arr[i] > max_sum:
                max_sum = left_sum[j] + arr[i]
        left_sum[i] = max_sum

    # Calculate maximum sum of decreasing subsequence
    for i in range(n - 1, -1, -1):
        max_sum = 0
        for j in range(i + 1, n):
            if arr[j] < arr[i] and right_sum[j] + arr[i] > max_sum:
                max_sum = right_sum[j] + arr[i]
        right_sum[i] = max_sum

    # Calculate maximum sum of bitonic subsequence
    max_bitonic_sum = 0
    for i in range(n):
        max_bitonic_sum = max(max_bitonic_sum, left_sum[i] + right_sum[i] - arr[i])

    return max_bitonic_sum

# Test cases
assert max_sum([1, 15, 51, 45, 33, 100, 12, 18, 9]) == 194
assert max_sum([80, 60, 30, 40, 20, 10]) == 210
assert max_sum([2, 3 ,14, 16, 21, 23, 29, 30]) == 138
