def max_sub_array_sum_repeated(arr, n, k):
    max_so_far = float('-inf')
    current_max = 0
    
    for i in range(len(arr) * k):
        current_max = max(arr[i % len(arr)], current_max + arr[i % len(arr)])
        max_so_far = max(max_so_far, current_max)
    
    return max_so_far

# Test cases
print(max_sub_array_sum_repeated([10, 20, -30, -1], 4, 3))  # Output: 30
print(max_sub_array_sum_repeated([-1, 10, 20], 3, 2))  # Output: 59
print(max_sub_array_sum_repeated([-1, -2, -3], 3, 3))  # Output: -1
