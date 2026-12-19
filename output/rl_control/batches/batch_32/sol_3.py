def max_sub_array_sum_repeated(arr, k, n):
    # If k is 1, we just need to find the maximum sum of the array
    if k == 1:
        return max_sub_array_sum(arr)
    
    # Calculate the total sum of the array
    total_sum = sum(arr) * k
    
    # Calculate the maximum sum of a contiguous subarray in the original array
    max_sub_array = max_sub_array_sum(arr)
    
    # If the maximum sum of the original array is greater than the total sum, return the maximum sum
    if max_sub_array > total_sum:
        return max_sub_array
    
    # If the maximum sum of the original array is equal to the total sum, return the maximum sum
    return max_sub_array
