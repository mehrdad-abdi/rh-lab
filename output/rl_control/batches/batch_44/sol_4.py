def max_sub_array_sum_repeated(arr, k, n):
    # Function to find maximum subarray sum in a single array
    def max_sub_array_sum(arr):
        max_so_far = max_current = arr[0]
        for i in range(1, len(arr)):
            max_current = max(arr[i], max_current + arr[i])
            max_so_far = max(max_so_far, max_current)
        return max_so_far
    
    # Calculate sum of each subarray in repeated array
    total_sum = k * sum(arr)
    
    # Find maximum subarray sum of the repeated array
    max_sum = max_sub_array_sum(total_sum)
    
    return max_sum
