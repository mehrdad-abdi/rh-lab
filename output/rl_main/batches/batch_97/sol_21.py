def max_sum(arr):
    n = len(arr)
    dp = [[0] * n for _ in range(n)]
    
    for i in range(n):
        dp[i][i] = arr[i]
        for j in range(i + 1, n):
            dp[i][j] = max(dp[i][j - 1] + arr[j], arr[j])
    
    max_sum = 0
    for i in range(n):
        for j in range(i, n):
            if i < j:
                max_sum = max(max_sum, dp[i][j] + dp[j][i])
            elif i == j:
                max_sum = max(max_sum, dp[i][j])
    
    return max_sum
