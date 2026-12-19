def max_sub_array_sum_repeated(arr, n, k):
    """
    Finds the largest sum of a contiguous subarray in the modified array
    formed by repeating the given array k times.
    
    :param arr: List of integers representing the original array.
    :param n: Size of the original array.
    :param k: Number of times the array is repeated.
    :return: Largest sum of a contiguous subarray in the repeated array.
    """
    max_sum = float('-inf')
    current_sum = 0
    
    # Sum of the first k * n elements of the array
    total_sum = sum(arr) * k
    
    for num in arr:
        # Calculate the sum of the current subarray
        current_sum += num
        
        # Update max_sum if the current_sum is greater
        max_sum = max(max_sum, current_sum)
        
        # If current_sum becomes negative, reset it to 0
        if current_sum < 0:
            current_sum = 0
    
    return max_sum

# Check function with provided data points
assert max_sub_array_sum_repeated([10, 20, -30, -1], 4, 3) == 30
assert max_sub_array_sum_repeated([-1, 10, 20], 3, 2) == 59
assert max_sub_array_sum_repeated([-1, -2, -3], 3, 3) == -1
