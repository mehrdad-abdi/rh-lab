def max_sub_array_sum_repeated(nums, n, k):
    # Calculate the sum of the original array and its repeated parts
    total_sum = sum(nums) * k
    # Initialize variables to find the maximum sum of a subarray
    max_sum = float('-inf')
    current_sum = 0
    
    # Iterate through the modified array to find the maximum sum of a subarray
    for num in nums * k:
        current_sum += num
        max_sum = max(max_sum, current_sum)
        # Reset current_sum to zero if it becomes negative
        if current_sum < 0:
            current_sum = 0
    
    return max_sum
