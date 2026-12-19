def zero_count(arr):
    """
    Calculate the ratio of zeroes to non-zeroes in an array of integers.

    Args:
    arr: List[int] - The input array of integers.

    Returns:
    float - The ratio of zeroes to non-zeroes in the array.
    """
    zero_count = arr.count(0)
    non_zero_count = sum(1 for num in arr if num != 0)
    if non_zero_count == 0:
        return 0.0
    return zero_count / non_zero_count
