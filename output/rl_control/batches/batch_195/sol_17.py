def max_sum(arr):
    n = len(arr)
    left_max = [0] * n
    right_max = [0] * n
    
    # Compute the maximum sum of increasing subsequence ending at each position
    for i in range(n):
        max_so_far = 0
        for j in range(i):
            if arr[j] < arr[i]:
                max_so_far = max(max_so_far, left_max[j])
        left_max[i] = max_so_far + arr[i]
    
    # Compute the maximum sum of decreasing subsequence starting at each position
    for i in range(n - 1, -1, -1):
        max_so_far = 0
        for j in range(i + 1, n):
            if arr[j] < arr[i]:
                max_so_far = max(max_so_far, right_max[j])
        right_max[i] = max_so_far + arr[i]
    
    # Compute the maximum sum of a bitonic subsequence
    max_bitonic_sum = 0
    for i in range(n):
        max_bitonic_sum = max(max_bitonic_sum, left_max[i] + right_max[i] - arr[i])
    
    return max_bitonic_sum

# Test cases
assert max_sum([1, 15, 51, 45, 33, 100, 12, 18, 9]) == 194
assert max_sum([80, 60, 30, 40, 20, 10]) == 210
assert max_sum([2, 3 ,14, 16, 21, 23, 29, 30]) == 138
