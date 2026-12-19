def max_sub_array_sum_repeated(arr, k, n):
    """
    Find the largest sum of a contiguous array in the modified array which is formed by repeating the given array k times.
    
    :param arr: List of integers.
    :param k: Integer, the number of times the array should be repeated.
    :param n: Integer, the length of the original array.
    :return: Integer, the maximum sum of a contiguous array in the modified array.
    """
    # Initialize the maximum sum, current sum, and maximum negative sum
    max_sum, current_sum, max_negative_sum = float('-inf'), 0, 0
    
    # Iterate through the array k times
    for _ in range(k):
        # Update the current sum by adding the current element
        current_sum += arr
        
        # Update the maximum sum if the current sum is greater
        max_sum = max(max_sum, current_sum)
        
        # Update the maximum negative sum if the current sum is negative and smaller
        max_negative_sum = max(max_negative_sum, current_sum)
        
        # Reset the current sum to 0 if it becomes negative
        if current_sum < 0:
            current_sum = 0
    
    # Return the maximum sum found
    return max_sum if max_sum > max_negative_sum else max_negative_sum
