def max_sub_array_sum_repeated(arr, k, n):
    """
    Finds the maximum sum of a contiguous subarray in an array which is formed by repeating the given array k times.
    
    Parameters:
    arr (list): The input array.
    k (int): The number of times the array is repeated.
    n (int): The number of elements in the repeated array.
    
    Returns:
    int: The maximum sum of the contiguous subarray.
    """
    max_sum = float('-inf')
    current_sum = 0
    for i in range(n * k):
        current_sum += arr[i % n]
        max_sum = max(max_sum, current_sum)
        if current_sum < 0:
            current_sum = 0
    return max_sum

# Check function with provided data points
assert max_sub_array_sum_repeated([10, 20, -30, -1], 4, 3) == 30
assert max_sub_array_sum_repeated([-1, 10, 20], 3, 2) == 59
assert max_sub_array_sum_repeated([-1, -2, -3], 3, 3) == -1
