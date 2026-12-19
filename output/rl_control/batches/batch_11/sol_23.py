def max_sub_array_sum_repeated(arr, k, n):
    """
    Calculate the maximum sum of a contiguous subarray in the modified array
    which is formed by repeating the given array k times.
    
    Parameters:
    arr (list): The original array.
    k (int): The number of times the array is repeated.
    n (int): The length of the array.
    
    Returns:
    int: The maximum sum of a contiguous subarray.
    """
    max_sum = arr[0]
    current_sum = arr[0]
    
    for i in range(1, n):
        current_sum = max(arr[i], current_sum + arr[i])
        max_sum = max(max_sum, current_sum)
    
    return max_sum * k
