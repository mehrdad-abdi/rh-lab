def max_sub_array_sum_repeated(nums, k, n):
    # Calculate the sum of the original array
    original_sum = sum(nums)
    if original_sum == 0:
        # If the sum of the array is zero, the maximum subarray sum is the sum of one array repeated k times
        return k * original_sum
    max_sum = 0
    current_sum = 0
    for num in nums * k:
        # Update the current sum
        current_sum += num
        # If the current sum is negative, reset it to zero
        if current_sum < 0:
            current_sum = 0
        # Update the maximum sum if the current sum is greater
        max_sum = max(max_sum, current_sum)
    return max_sum
