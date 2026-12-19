def max_sub_array_sum_repeated(arr, k, n):
    """
    Find the largest sum of a contiguous array in the modified array which is formed by repeating the given array k times.
    """
    arr = arr * k
    total_sum = max_sum = arr[0]
    for i in range(1, len(arr)):
        total_sum = max(arr[i], total_sum + arr[i])
        max_sum = max(max_sum, total_sum)
    return max_sum
