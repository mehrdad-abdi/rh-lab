def max_sub_array_sum_repeated(arr, n, k):
    # Concatenate the given array with itself k-1 times
    modified_arr = arr * k
    
    # Calculate the maximum subarray sum using Kadane's algorithm
    max_sum = float('-inf')
    current_sum = 0
    
    for num in modified_arr:
        current_sum += num
        if current_sum > max_sum:
            max_sum = current_sum
    
    return max_sum
