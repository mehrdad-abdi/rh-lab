def max_sub_array_sum_repeated(nums, k, n):
    # Calculate the maximum subarray sum for a single array
    max_sum = nums[0]
    current_sum = nums[0]
    
    for num in nums[1:]:
        current_sum = max(num, current_sum + num)
        max_sum = max(max_sum, current_sum)
    
    # If the total sum is negative, return the maximum sum of a single array
    if total_sum < 0:
        return max_sum
    
    # Calculate the total sum of the repeated array
    total_sum = max_sum * k
    
    # Calculate the maximum subarray sum for the repeated array
    max_repeated_sum = nums[0]
    current_repeated_sum = nums[0]
    
    for num in nums[1:]:
        current_repeated_sum = max(num, current_repeated_sum + num)
        max_repeated_sum = max(max_repeated_sum, current_repeated_sum)
    
    return max(max_repeated_sum, total_sum - max_repeated_sum)
