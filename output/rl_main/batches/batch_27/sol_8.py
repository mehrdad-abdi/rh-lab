import itertools

def max_sum(arr):
    n = len(arr)
    dp = [[0] * n for _ in range(n)]

    # Fill up the dp table
    for i in range(n):
        for j in range(i):
            if arr[i] > arr[j]:
                dp[i][j] = max(dp[i][j], dp[j][i] + arr[i])

    max_sum = 0
    # Find the maximum sum of a bitonic subsequence
    for i in range(n):
        for j in range(i, n):
            if arr[i] <= arr[j]:
                for k in range(i, j):
                    max_sum = max(max_sum, dp[i][k] + dp[k][j] + arr[i] + arr[j])

    return max_sum
