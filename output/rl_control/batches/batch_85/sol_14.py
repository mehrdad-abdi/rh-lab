def max_sub_array_sum_repeated(arr, repeat, times):
    """
    Find the largest sum of a contiguous array in the modified array which is formed by repeating the given array k times.
    
    :param arr: List of integers.
    :param repeat: Number of times the array is repeated.
    :param times: Number of times the array is repeated.
    :return: Largest sum of a contiguous array.
    """
    total_sum = 0
    current_sum = 0
    max_sum = float('-inf')
    
    for num in arr * repeat * times:
        current_sum += num
        max_sum = max(max_sum, current_sum)
        if current_sum < 0:
            current_sum = 0
    
    return max_sum

# Check function with provided data points
assert max_sub_array_sum_repeated([10, 20, -30, -1], 4, 3) == 30
assert max_sub_array_sum_repeated([-1, 10, 20], 3, 2) == 59
assert max_sub_array_sum_repeated([-1, -2, -3], 3, 3) == -1
