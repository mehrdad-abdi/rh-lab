def max_sum(arr):
    n = len(arr)
    dp = [[0] * n for _ in range(2)]
    dp[0][0] = arr[0]
    dp[1][0] = arr[0]

    for i in range(1, n):
        # Calculate the maximum sum of increasing subsequence ending at i
        dp[0][i] = max(dp[0][i - 1], dp[1][i - 1]) + arr[i]
        # Calculate the maximum sum of decreasing subsequence ending at i
        dp[1][i] = max(dp[0][i - 1], dp[1][i - 1]) + arr[i]

    # The maximum sum of a bitonic subsequence is the maximum value in either
    # the maximum increasing subsequence or the maximum decreasing subsequence
    return max(max(dp[0]), max(dp[1]))
