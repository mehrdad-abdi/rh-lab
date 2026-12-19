def max_sub_array_sum_repeated(arr, n, k):
    # Concatenate the array k times to form a new array
    concatenated_arr = arr * k
    max_sum = float('-inf')
    current_sum = 0
    
    # Iterate through the concatenated array to find the maximum sum of a subarray
    for num in concatenated_arr:
        current_sum = max(num, current_sum + num)
        max_sum = max(max_sum, current_sum)
    
    return max_sum

# Check function with provided data points
assert max_sub_array_sum_repeated([10, 20, -30, -1], 4, 3) == 30
assert max_sub_array_sum_repeated([-1, 10, 20], 3, 2) == 59
assert max_sub_array_sum_repeated([-1, -2, -3], 3, 3) == -1
