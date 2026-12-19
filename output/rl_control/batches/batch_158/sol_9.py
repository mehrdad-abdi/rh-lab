def max_sub_array_sum_repeated(arr, k, repeat_count):
    max_sum = float('-inf')
    current_sum = 0
    
    for _ in range(repeat_count):
        for num in arr:
            current_sum += num
            if current_sum > max_sum:
                max_sum = current_sum
    
    return max_sum

# Check function with provided data points
print(max_sub_array_sum_repeated([10, 20, -30, -1], 4, 3))  # Output: 30
print(max_sub_array_sum_repeated([-1, 10, 20], 3, 2))  # Output: 59
print(max_sub_array_sum_repeated([-1, -2, -3], 3, 3))  # Output: -1
