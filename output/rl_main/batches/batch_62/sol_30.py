from itertools import accumulate

def max_sum(arr):
    n = len(arr)
    dp = [0] * n
    dp[0] = arr[0]
    
    # Calculate the maximum sum of increasing subsequence ending at each index
    for i in range(1, n):
        for j in range(i):
            if arr[j] < arr[i]:
                dp[i] = max(dp[i], dp[j] + arr[i])
    
    # Calculate the maximum sum of decreasing subsequence ending at each index
    dp_inv = [0] * n
    dp_inv[n-1] = arr[n-1]
    for i in range(n-2, -1, -1):
        for j in range(i+1, n):
            if arr[j] < arr[i]:
                dp_inv[i] = max(dp_inv[i], dp_inv[j] + arr[i])
    
    # Calculate the maximum sum of a bitonic subsequence
    max_bitonic = 0
    for i in range(n):
        max_bitonic = max(max_bitonic, dp[i] + dp_inv[i] - arr[i])
    
    return max_bitonic
