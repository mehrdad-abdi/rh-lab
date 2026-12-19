def max_sum(arr):
    n = len(arr)
    max_ascending = [0] * n
    max_descending = [0] * n
    
    # Calculate max_ascending
    for i in range(n):
        for j in range(i):
            if arr[j] < arr[i] and max_ascending[i] < max_ascending[j] + arr[i]:
                max_ascending[i] = max_ascending[j] + arr[i]
    
    # Calculate max_descending
    for i in range(n - 1, -1, -1):
        for j in range(i + 1, n):
            if arr[j] < arr[i] and max_descending[i] < max_descending[j] + arr[i]:
                max_descending[i] = max_descending[j] + arr[i]
    
    # Find the maximum sum of a bitonic subsequence
    max_bitonic_sum = 0
    for i in range(n):
        max_bitonic_sum = max(max_bitonic_sum, max_ascending[i] + max_descending[i] - arr[i])
    
    return max_bitonic_sum

# Test cases
assert max_sum([1, 15, 51, 45, 33, 100, 12, 18, 9]) == 194
assert max_sum([80, 60, 30, 40, 20, 10]) == 210
assert max_sum([2, 3 ,14, 16, 21, 23, 29, 30]) == 138
