def max_sub_array_sum_repeated(arr, n, k):
    """
    Find the largest sum of a contiguous subarray in the modified array which is formed by repeating the given array k times.
    
    :param arr: List of integers
    :param n: Size of the original array
    :param k: Number of times the array is repeated
    :return: Maximum sum of a contiguous subarray
    """
    max_sum = float('-inf')
    current_sum = 0
    for i in range(len(arr) * k):
        current_sum += arr[i % n]
        max_sum = max(max_sum, current_sum)
        if current_sum < 0:
            current_sum = 0
    return max_sum
