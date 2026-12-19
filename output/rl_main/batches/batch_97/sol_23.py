import itertools

def max_sum(arr):
    n = len(arr)
    dp = [[0] * n for _ in range(n)]
    max_sum_value = 0
    
    # Fill the dp table
    for i in range(n):
        for j in range(i, n):
            if i == j:
                dp[i][j] = arr[i]
            else:
                dp[i][j] = max(dp[i-1][j], dp[i][j-1]) + arr[j]
            max_sum_value = max(max_sum_value, dp[i][j])
    
    return max_sum_value
