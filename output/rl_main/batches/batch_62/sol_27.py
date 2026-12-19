def max_sum(arr):
    n = len(arr)
    dp = [[0] * n for _ in range(2)]
    result = 0
    
    # Fill dp table
    for i in range(n):
        for j in range(n):
            if i > j:
                dp[i][1] = max(dp[i][1], dp[j][1] + arr[i])
            else:
                dp[i][0] = max(dp[i][0], dp[j][0] + arr[i])
    
    # Find maximum sum of bitonic subsequence
    for i in range(n):
        result = max(result, max(dp[i][0], dp[i][1]))
    
    return result
