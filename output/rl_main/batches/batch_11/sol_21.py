def max_sub_array_sum_repeated(arr, k, n):
    max_sum, current_sum = float('-inf'), 0
    
    # Find the maximum subarray sum in the original array
    for num in arr:
        current_sum = max(num, current_sum + num)
        max_sum = max(max_sum, current_sum)
    
    # If all elements are negative, the maximum sum is the maximum element
    if max_sum < 0:
        return max_sum
    
    # Find the maximum sum of a subarray with length n
    for _ in range(n - 1):
        current_sum = max(arr[0], current_sum + arr[0])
        max_sum = max(max_sum, current_sum)
    
    # Multiply the maximum sum by k
    return max_sum * k
