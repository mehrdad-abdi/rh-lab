def max_sub_array_sum_repeated(arr, k, n):
    """
    Find the largest sum of a contiguous array in the modified array which is formed by repeating the given array k times.
    
    Parameters:
    arr (list): The original array.
    k (int): The number of times the array is repeated.
    n (int): The length of the original array.
    
    Returns:
    int: The maximum sum of a contiguous subarray in the modified array.
    """
    max_sum = -float('inf')
    current_sum = 0
    for i in range(n * k):
        current_sum += arr[i % n]
        max_sum = max(max_sum, current_sum)
        if current_sum < 0:
            current_sum = 0
    return max_sum
