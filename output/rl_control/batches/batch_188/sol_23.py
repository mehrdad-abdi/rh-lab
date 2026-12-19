def max_sum(arr):
    n = len(arr)
    if n == 0:
        return 0
    
    dp_up = [0] * n
    dp_down = [0] * n
    
    # Compute maximum sum of increasing subsequence ending at each element
    max_sum_up = arr[0]
    for i in range(1, n):
        dp_up[i] = max(max_sum_up, arr[i])
        max_sum_up = max(max_sum_up, dp_up[i])
    
    # Compute maximum sum of decreasing subsequence ending at each element
    max_sum_down = arr[-1]
    for i in range(n - 2, -1, -1):
        dp_down[i] = max(max_sum_down, arr[i])
        max_sum_down = max(max_sum_down, dp_down[i])
    
    max_sum_bitonic = 0
    # Compute maximum sum of bitonic subsequence
    for i in range(n):
        max_sum_bitonic = max(max_sum_bitonic, dp_up[i] + dp_down[i] - arr[i])
    
    return max_sum_bitonic

# Test cases
assert max_sum([1, 15, 51, 45, 33, 100, 12, 18, 9]) == 194
assert max_sum([80, 60, 30, 40, 20, 10]) == 210
assert max_sum([2, 3 ,14, 16, 21, 23, 29, 30]) == 138
