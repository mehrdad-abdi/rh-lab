def max_sum(arr):
    n = len(arr)
    dp_up = [0] * n
    dp_down = [0] * n
    
    # Calculate the maximum sum of a increasing subsequence ending at each element
    for i in range(n):
        max_sum = 0
        for j in range(i):
            if arr[i] > arr[j]:
                max_sum = max(max_sum, dp_up[j])
        dp_up[i] = max_sum + arr[i]
    
    # Calculate the maximum sum of a decreasing subsequence starting at each element
    for i in range(n-1, -1, -1):
        max_sum = 0
        for j in range(i+1, n):
            if arr[i] > arr[j]:
                max_sum = max(max_sum, dp_down[j])
        dp_down[i] = max_sum + arr[i]
    
    # Find the maximum sum of a bitonic subsequence
    max_bitonic_sum = 0
    for i in range(n):
        max_bitonic_sum = max(max_bitonic_sum, dp_up[i] + dp_down[i] - arr[i])
    
    return max_bitonic_sum

# Test cases
assert max_sum([1, 15, 51, 45, 33, 100, 12, 18, 9]) == 194
assert max_sum([80, 60, 30, 40, 20, 10]) == 210
assert max_sum([2, 3 ,14, 16, 21, 23, 29, 30]) == 138
