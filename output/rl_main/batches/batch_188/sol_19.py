def max_sum(arr):
    n = len(arr)
    dp = [[0] * n for _ in range(n)]
    
    for length in range(1, n + 1):
        for i in range(n - length + 1):
            j = i + length - 1
            if length == 1:
                dp[i][j] = arr[i]
            else:
                dp[i][j] = max(arr[i], arr[j])
                for k in range(i + 1, j):
                    dp[i][j] = max(dp[i][j], dp[i][k] + dp[k + 1][j])
    
    max_sum = 0
    for i in range(n):
        for j in range(n):
            if dp[i][j] > max_sum:
                max_sum = dp[i][j]
    
    return max_sum
