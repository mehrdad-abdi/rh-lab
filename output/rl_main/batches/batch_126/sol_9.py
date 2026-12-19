def max_sum(arr):
    n = len(arr)
    dp = [0] * n
    dp[n-1] = arr[n-1]
    
    for i in range(n-2, -1, -1):
        for j in range(i+1, n):
            if arr[i] < arr[j]:
                dp[i] = max(dp[i], dp[j] + arr[i])
    
    result = 0
    for i in range(n):
        result = max(result, dp[i])
    
    return result
