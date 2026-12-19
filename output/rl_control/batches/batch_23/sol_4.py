def max_sub_array_sum_repeated(nums, k, n):
    # Calculate the sum of the original array
    original_sum = sum(nums)
    # If the original array sum is negative, it cannot be part of the solution
    if original_sum < 0:
        return 0
    # Calculate the total sum of the modified array
    total_sum = original_sum * k
    # Calculate the maximum subarray sum of the modified array
    max_sub_array_sum = max(nums)
    # Calculate the total sum of the subarrays that can be formed by repeating the modified array
    total_sum_subarrays = (n // k) * max_sub_array_sum
    # Calculate the remaining elements that can be used to form more subarrays
    remaining_elements = n % k
    # Calculate the maximum subarray sum of the remaining elements
    max_subarray_sum_remaining = sum(nums[:remaining_elements])
    # Return the total sum of the modified array minus the maximum subarray sum of the remaining elements
    return total_sum - max_subarray_sum_remaining
