def max_sub_array_sum_repeated(arr, k, times):
    # Concatenate the given array with itself k times
    modified_array = arr * times
    # Find the maximum sum of a contiguous subarray in the modified array
    max_sum = float('-inf')
    current_sum = 0
    for num in modified_array:
        current_sum = max(num, current_sum + num)
        max_sum = max(max_sum, current_sum)
    return max_sum

# Test cases
assert max_sub_array_sum_repeated([10, 20, -30, -1], 4, 3) == 30
assert max_sub_array_sum_repeated([-1, 10, 20], 3, 2) == 59
assert max_sub_array_sum_repeated([-1, -2, -3], 3, 3) == -1
