def max_sum(arr):
    n = len(arr)
    # Initialize the sum array where sum[i] represents the maximum sum of
    # bitonic subsequence ending at index i
    sum_arr = [0] * n
    # Initialize the max sum array where max_sum[i] represents the maximum sum of
    # bitonic subsequence starting at index i
    max_sum_arr = [0] * n
    # Initialize the dp arrays to store the maximum and minimum sums of increasing
    # and decreasing subsequences respectively
    dp_increasing = [0] * n
    dp_decreasing = [0] * n
    
    # Calculate the maximum sum of bitonic subsequence ending at each index
    for i in range(n):
        dp_increasing[i] = arr[i]
        for j in range(i):
            if arr[j] < arr[i] and dp_increasing[j] + arr[i] > dp_increasing[i]:
                dp_increasing[i] = dp_increasing[j] + arr[i]
        sum_arr[i] = dp_increasing[i]
    
    # Calculate the maximum sum of bitonic subsequence starting at each index
    for i in range(n - 1, -1, -1):
        dp_decreasing[i] = arr[i]
        for j in range(i + 1, n):
            if arr[j] < arr[i] and dp_decreasing[j] + arr[i] > dp_decreasing[i]:
                dp_decreasing[i] = dp_decreasing[j] + arr[i]
        max_sum_arr[i] = dp_decreasing[i]
    
    # Calculate the maximum sum of bitonic subsequence
    max_sum = 0
    for i in range(n):
        max_sum = max(max_sum, sum_arr[i] + max_sum_arr[i])
    
    return max_sum

# Test cases
assert max_sum([1, 15, 51, 45, 33, 100, 12, 18, 9]) == 194
assert max_sum([80, 60, 30, 40, 20, 10]) == 210
assert max_sum([2, 3, 14, 16, 21, 23, 29, 30]) == 138
