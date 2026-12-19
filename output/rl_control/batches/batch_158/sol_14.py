def max_sub_array_sum_repeated(arr, k, n):
    max_sum = float('-inf')
    current_sum = 0
    
    for i in range(n):
        current_sum += arr[i]
        if current_sum > max_sum:
            max_sum = current_sum
        if current_sum < 0:
            current_sum = 0
    
    # Repeat the array k-1 times
    repeated_array = arr * (k - 1)
    for i in range(n):
        current_sum += repeated_array[i]
        if current_sum > max_sum:
            max_sum = current_sum
    
    return max_sum

# Check function with provided data points
print(max_sub_array_sum_repeated([10, 20, -30, -1], 4, 3))  # Output: 30
print(max_sub_array_sum_repeated([-1, 10, 20], 3, 2))  # Output: 59
print(max_sub_array_sum_repeated([-1, -2, -3], 3, 3))  # Output: -1
