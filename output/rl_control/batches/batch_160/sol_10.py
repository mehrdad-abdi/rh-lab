def max_sum(arr):
    n = len(arr)
    dp_increasing = [arr[i] for i in range(n)]
    dp_decreasing = [arr[i] for i in range(n)]
    
    # Fill dp_increasing table
    for i in range(1, n):
        for j in range(i):
            if arr[i] > arr[j] and dp_increasing[i] < dp_increasing[j] + arr[i]:
                dp_increasing[i] = dp_increasing[j] + arr[i]
    
    # Fill dp_decreasing table
    for i in range(n - 2, -1, -1):
        for j in range(i + 1, n):
            if arr[i] > arr[j] and dp_decreasing[i] < dp_decreasing[j] + arr[i]:
                dp_decreasing[i] = dp_decreasing[j] + arr[i]
    
    # Find the maximum sum of a bitonic subsequence
    max_sum = 0
    for i in range(n):
        max_sum = max(max_sum, dp_increasing[i] + dp_decreasing[i] - arr[i])
    
    return max_sum

# Test cases
assert max_sum([1, 15, 51, 45, 33, 100, 12, 18, 9]) == 194
assert max_sum([80, 60, 30, 40, 20, 10]) == 210
assert max_sum([2, 3, 14, 16, 21, 23, 29, 30]) == 138
