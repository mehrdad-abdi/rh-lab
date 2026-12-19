def max_sub_array_sum_repeated(arr, n, k):
    # Helper function to find the maximum sum of a subarray
    def max_sum_subarray(arr):
        max_current = max_global = arr[0]
        for num in arr[1:]:
            max_current = max(num, max_current + num)
            max_global = max(max_global, max_current)
        return max_global
    
    # Calculate the sum of the original array
    total_sum = sum(arr)
    if total_sum == 0:
        # If the sum of the array is zero, the maximum sum is zero
        return 0
    
    # Calculate the maximum sum of a subarray in the repeated array
    # This is done by repeating the array k times and finding the maximum sum subarray
    repeated_arr = arr * k
    max_sum = max_sum_subarray(repeated_arr)
    
    # If the sum of the array is positive, the maximum sum of a subarray in the repeated array
    # is the same as the maximum sum of the array
    return max_sum if total_sum > 0 else max_sum * k
