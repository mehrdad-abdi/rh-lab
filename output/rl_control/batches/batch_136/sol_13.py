def max_sum(arr):
    n = len(arr)
    if n == 0:
        return 0
    
    # Initialize the dp arrays for increasing and decreasing subsequences
    inc_dp = [arr[i] for i in range(n)]
    dec_dp = [arr[i] for i in range(n)]
    
    # Calculate the increasing subsequences
    for i in range(1, n):
        for j in range(i):
            if arr[j] < arr[i] and inc_dp[i] < inc_dp[j] + arr[i]:
                inc_dp[i] = inc_dp[j] + arr[i]
    
    # Calculate the decreasing subsequences
    for i in range(n - 2, -1, -1):
        for j in range(i + 1, n):
            if arr[j] < arr[i] and dec_dp[i] < dec_dp[j] + arr[i]:
                dec_dp[i] = dec_dp[j] + arr[i]
    
    # Find the maximum sum of bitonic subsequences
    max_sum = 0
    for i in range(n):
        max_sum = max(max_sum, inc_dp[i] + dec_dp[i] - arr[i])
    
    return max_sum

# Test cases
assert max_sum([1, 15, 51, 45, 33, 100, 12, 18, 9]) == 194
assert max_sum([80, 60, 30, 40, 20, 10]) == 210
assert max_sum([2, 3, 14, 16, 21, 23, 29, 30]) == 138
