def max_sum(arr):
    n = len(arr)
    if n == 0:
        return 0
    
    # Initialize the dp arrays for increasing and decreasing subsequences
    increasing_dp = [0] * n
    decreasing_dp = [0] * n
    
    # Fill the dp arrays
    for i in range(n):
        increasing_dp[i] = arr[i]
        decreasing_dp[i] = arr[i]
        for j in range(i):
            if arr[j] < arr[i] and increasing_dp[j] + arr[i] > increasing_dp[i]:
                increasing_dp[i] = increasing_dp[j] + arr[i]
            if arr[j] > arr[i] and decreasing_dp[j] + arr[i] > decreasing_dp[i]:
                decreasing_dp[i] = decreasing_dp[j] + arr[i]
    
    # Find the maximum sum of bitonic subsequences
    max_sum = 0
    for i in range(n):
        max_sum = max(max_sum, increasing_dp[i] + decreasing_dp[i] - arr[i])
    
    return max_sum

# Check function to verify the correctness of the solution
def check_solution():
    assert max_sum([1, 15, 51, 45, 33, 100, 12, 18, 9]) == 194
    assert max_sum([80, 60, 30, 40, 20, 10]) == 210
    assert max_sum([2, 3 ,14, 16, 21, 23, 29, 30]) == 138
    print("All test cases passed!")

check_solution()
