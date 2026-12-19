def max_sub_array_sum_repeated(arr, n, k):
    # Function to calculate the maximum subarray sum using Kadane's algorithm
    def kadane_sum(arr):
        max_sum = current_sum = arr[0]
        for num in arr[1:]:
            current_sum = max(num, current_sum + num)
            max_sum = max(max_sum, current_sum)
        return max_sum
    
    # Calculate the sum of the original array
    original_sum = sum(arr)
    
    # Calculate the maximum sum of a contiguous subarray in the repeated array
    max_sum_in_array = kadane_sum(arr)
    
    # If the repeated array contains all negative numbers, return the maximum sum of a contiguous subarray
    if max_sum_in_array <= 0:
        return original_sum
    
    # Calculate the number of complete cycles in the repeated array
    complete_cycles = k // len(arr)
    
    # Calculate the sum of the maximum sum subarray in each complete cycle
    total_sum_in_cycles = complete_cycles * max_sum_in_array
    
    # Calculate the sum of the maximum sum subarray in the remaining incomplete cycle
    remaining_cycle = k % len(arr)
    remaining_sum = kadane_sum(arr[:remaining_cycle])
    
    # Return the maximum sum of the contiguous subarray in the repeated array
    return total_sum_in_cycles + remaining_sum
