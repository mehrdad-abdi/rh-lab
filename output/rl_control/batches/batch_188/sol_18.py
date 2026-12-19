def max_sum(arr):
    n = len(arr)
    dp_up = [0] * n
    dp_down = [0] * n
    
    # Fill dp_up array
    for i in range(n):
        dp_up[i] = arr[i]
        for j in range(i):
            if arr[j] < arr[i] and dp_up[i] < dp_up[j] + arr[i]:
                dp_up[i] = dp_up[j] + arr[i]
    
    # Fill dp_down array
    for i in range(n - 1, -1, -1):
        dp_down[i] = arr[i]
        for j in range(i + 1, n):
            if arr[j] < arr[i] and dp_down[i] < dp_down[j] + arr[i]:
                dp_down[i] = dp_down[j] + arr[i]
    
    # Find the maximum sum of bitonic subsequence
    max_sum_bitonic = 0
    for i in range(n):
        max_sum_bitonic = max(max_sum_bitonic, dp_up[i] + dp_down[i] - arr[i])
    
    return max_sum_bitonic

# Test cases
assert max_sum([1, 15, 51, 45, 33, 100, 12, 18, 9]) == 194
assert max_sum([80, 60, 30, 40, 20, 10]) == 210
assert max_sum([2, 3 ,14, 16, 21, 23, 29, 30]) == 138
