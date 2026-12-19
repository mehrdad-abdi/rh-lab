def max_sub_array_sum_repeated(arr, k, n):
    """
    Finds the largest sum of a contiguous array in the modified array which is formed by repeating the given array k times.
    
    Parameters:
    arr (list): The original array.
    k (int): The number of times the array is repeated.
    n (int): The size of the subarray to consider for the maximum sum.
    
    Returns:
    int: The largest sum of a contiguous subarray in the modified array.
    """
    max_sum = float('-inf')
    current_sum = 0
    
    for i in range(k * n):
        current_sum += arr[i % n]
        max_sum = max(max_sum, current_sum)
        if current_sum < 0:
            current_sum = 0
    
    return max_sum

# Check function with provided data points
assert max_sub_array_sum_repeated([10, 20, -30, -1], 4, 3) == 30
assert max_sub_array_sum_repeated([-1, 10, 20], 3, 2) == 59
assert max_sub_array_sum_repeated([-1, -2, -3], 3, 3) == -1
