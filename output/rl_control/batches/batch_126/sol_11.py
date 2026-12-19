def max_sum(arr):
    n = len(arr)
    max_sum_left = [0] * n
    max_sum_right = [0] * n
    
    # Calculate max sum of increasing subsequences
    for i in range(n):
        max_sum_left[i] = arr[i]
        for j in range(i):
            if arr[j] < arr[i] and max_sum_left[i] < max_sum_left[j] + arr[i]:
                max_sum_left[i] = max_sum_left[j] + arr[i]
    
    # Calculate max sum of decreasing subsequences
    for i in range(n - 1, -1, -1):
        max_sum_right[i] = arr[i]
        for j in range(i + 1, n):
            if arr[j] < arr[i] and max_sum_right[i] < max_sum_right[j] + arr[i]:
                max_sum_right[i] = max_sum_right[j] + arr[i]
    
    # Calculate max sum of bitonic subsequences
    max_sum_bitonic = 0
    for i in range(n):
        max_sum_bitonic = max(max_sum_bitonic, max_sum_left[i] + max_sum_right[i] - arr[i])
    
    return max_sum_bitonic

# Test cases
assert max_sum([1, 15, 51, 45, 33, 100, 12, 18, 9]) == 194
assert max_sum([80, 60, 30, 40, 20, 10]) == 210
assert max_sum([2, 3 ,14, 16, 21, 23, 29, 30]) == 138
