def max_sub_array_sum_repeated(arr, k, times):
    # Calculate the total array length
    total_length = len(arr) * times
    max_sum = float('-inf')
    current_sum = 0
    
    # Iterate through the modified array
    for num in arr * times:
        current_sum += num
        if current_sum > max_sum:
            max_sum = current_sum
        if current_sum < 0:
            current_sum = 0
            
    return max_sum

# Check function with provided data points
assert max_sub_array_sum_repeated([10, 20, -30, -1], 4, 3) == 30
assert max_sub_array_sum_repeated([-1, 10, 20], 3, 2) == 59
assert max_sub_array_sum_repeated([-1, -2, -3], 3, 3) == -1
