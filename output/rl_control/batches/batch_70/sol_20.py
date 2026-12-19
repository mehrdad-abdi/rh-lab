def max_sum(arr):
    if not arr:
        return 0
    
    n = len(arr)
    dp = [[0] * n for _ in range(n)]
    
    # Initialize the dp array
    for i in range(n):
        dp[i][i] = arr[i]
        for j in range(i + 1, n):
            dp[i][j] = max(arr[j], dp[i][j - 1] + arr[j])
    
    # Find the maximum sum of bitonic subsequence
    max_sum = 0
    for i in range(n):
        for j in range(i + 1, n):
            max_sum = max(max_sum, dp[i][j])
    
    return max_sum
