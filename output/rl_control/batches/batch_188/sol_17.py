def max_sum(arr):
    n = len(arr)
    if n == 0:
        return 0

    # Initialize the dp arrays
    inc = [arr[i] for i in range(n)]
    dec = [arr[i] for i in range(n)]
    max_sum_arr = [arr[i] for i in range(n)]

    # Compute the maximum sum of increasing subsequence
    for i in range(1, n):
        for j in range(i):
            if arr[i] > arr[j] and inc[i] < inc[j] + arr[i]:
                inc[i] = inc[j] + arr[i]

    # Compute the maximum sum of decreasing subsequence
    for i in range(n - 2, -1, -1):
        for j in range(i + 1, n):
            if arr[i] > arr[j] and dec[i] < dec[j] + arr[i]:
                dec[i] = dec[j] + arr[i]

    # Compute the maximum sum of bitonic subsequence
    for i in range(n):
        max_sum_arr[i] = inc[i] + dec[i] - arr[i]

    # Return the maximum sum found
    return max(max_sum_arr)

# Test cases
assert max_sum([1, 15, 51, 45, 33, 100, 12, 18, 9]) == 194
assert max_sum([80, 60, 30, 40, 20, 10]) == 210
assert max_sum([2, 3, 14, 16, 21, 23, 29, 30]) == 138
