def max_sub_array_sum_repeated(nums, n, k):
    # Concatenate the array k times
    repeated_nums = nums * k
    
    # Calculate the maximum subarray sum using Kadane's algorithm
    max_sum = float('-inf')
    current_sum = 0
    
    for num in repeated_nums:
        current_sum = max(num, current_sum + num)
        max_sum = max(max_sum, current_sum)
    
    return max_sum

# Check function with provided data points
assert max_sub_array_sum_repeated([10, 20, -30, -1], 4, 3) == 30
assert max_sub_array_sum_repeated([-1, 10, 20], 3, 2) == 59
assert max_sub_array_sum_repeated([-1, -2, -3], 3, 3) == -1
