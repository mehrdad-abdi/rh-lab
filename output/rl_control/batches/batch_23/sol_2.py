def max_sub_array_sum_repeated(arr, k, n):
    # Calculate the total sum of the array
    total_sum = sum(arr) * n
    
    # Find the maximum subarray sum for the original array
    max_sum = float('-inf')
    current_sum = 0
    for num in arr:
        current_sum += num
        if current_sum > max_sum:
            max_sum = current_sum
    
    # If the maximum subarray sum for the original array is positive, return it
    if max_sum > 0:
        return max_sum
    
    # If the maximum subarray sum for the original array is zero, return the total sum
    else:
        return total_sum
