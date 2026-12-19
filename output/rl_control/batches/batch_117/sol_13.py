from typing import List

def max_sum(arr: List[int]) -> int:
    n = len(arr)
    dp = [[0] * n for _ in range(n)]
    
    # Initialize the dp table
    for i in range(n):
        dp[i][i] = arr[i]
    
    # Fill the dp table
    for length in range(2, n + 1):
        for start in range(n - length + 1):
            end = start + length - 1
            if arr[start] < arr[end]:
                dp[start][end] = arr[start] + max(dp[start + 1][end], dp[start][end - 1])
            elif arr[start] > arr[end]:
                dp[start][end] = arr[end] + max(dp[start + 1][end], dp[start][end - 1])
            else:
                dp[start][end] = arr[start] + dp[start + 1][end - 1]
    
    # Find the maximum sum of a bitonic subsequence
    max_sum_bitonic = 0
    for i in range(n):
        for j in range(i, n):
            max_sum_bitonic = max(max_sum_bitonic, dp[i][j])
    
    return max_sum_bitonic

# Check function with provided data points
assert max_sum([1, 15, 51, 45, 33, 100, 12, 18, 9]) == 194
assert max_sum([80, 60, 30, 40, 20, 10]) == 210
assert max_sum([2, 3, 14, 16, 21, 23, 29, 30]) == 138
