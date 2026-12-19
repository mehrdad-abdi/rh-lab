def max_sub_array_sum_repeated(nums, k, n):
    # Calculate the sum of the original array
    total_sum = sum(nums)
    
    # If the total sum is negative, the maximum sum is the sum of the first n elements
    if total_sum < 0:
        return n * total_sum
    
    # Initialize variables to track the maximum sum and the current sum
    max_sum = nums[0]
    current_sum = nums[0]
    
    # Iterate through the array k times
    for i in range(1, k * n):
        # Update the current sum to be the maximum of the current element or the sum of the current element and the previous current sum
        current_sum = max(nums[i % n], current_sum + nums[i % n])
        
        # Update the maximum sum if the current sum is greater
        max_sum = max(max_sum, current_sum)
    
    return max_sum
