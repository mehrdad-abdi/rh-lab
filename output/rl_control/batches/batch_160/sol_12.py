def max_sum(arr):
    n = len(arr)
    left_max = [0] * n
    right_max = [0] * n
    
    # Calculate the maximum sum of increasing subsequences
    for i in range(n):
        left_max[i] = arr[i]
        for j in range(i):
            if arr[j] < arr[i] and left_max[i] < left_max[j] + arr[i]:
                left_max[i] = left_max[j] + arr[i]
    
    # Calculate the maximum sum of decreasing subsequences
    for i in range(n-1, -1, -1):
        right_max[i] = arr[i]
        for j in range(i+1, n):
            if arr[j] < arr[i] and right_max[i] < right_max[j] + arr[i]:
                right_max[i] = right_max[j] + arr[i]
    
    # Calculate the maximum sum of bitonic subsequences
    max_sum = 0
    for i in range(n):
        max_sum = max(max_sum, left_max[i] + right_max[i] - arr[i])
    
    return max_sum

# Test cases
assert max_sum([1, 15, 51, 45, 33, 100, 12, 18, 9]) == 194
assert max_sum([80, 60, 30, 40, 20, 10]) == 210
assert max_sum([2, 3, 14, 16, 21, 23, 29, 30]) == 138
