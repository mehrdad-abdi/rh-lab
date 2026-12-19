def zero_count(arr):
    zero_count = arr.count(0)
    non_zero_count = len(arr) - zero_count
    if zero_count == 0 or non_zero_count == 0:
        return 0.0
    return zero_count / non_zero_count
