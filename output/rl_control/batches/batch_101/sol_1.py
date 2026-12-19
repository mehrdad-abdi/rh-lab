def max_sum(arr):
    if not arr:
        return 0
    
    n = len(arr)
    dp = [[0] * n for _ in range(2)]
    
    # Initialize the first row
    for i in range(n):
        dp[0][i] = arr[i]
    
    # Initialize the second row
    for i in range(n):
        dp[1][i] = arr[i]
    
    # Fill the dp table
    for i in range(1, n):
        for j in range(i):
            if arr[i] > arr[j] and dp[0][j] + arr[i] > dp[0][i]:
                dp[0][i] = dp[0][j] + arr[i]
            if arr[i] < arr[j] and dp[1][j] + arr[i] > dp[1][i]:
                dp[1][i] = dp[1][j] + arr[i]
    
    # Find the maximum sum bitonic subsequence
    max_sum = float('-inf')
    for i in range(n):
        max_sum = max(max_sum, max(dp[0][i], dp[1][i]))
    
    return max_sum

# Check function with provided data points
assert max_sum([1, 15, 51, 45, 33, 100, 12, 18, 9]) == 194
assert max_sum([80, 60, 30, 40, 20, 10]) == 210
assert max_sum([2, 3 ,14, 16, 21, 23, 29, 30]) == 138
