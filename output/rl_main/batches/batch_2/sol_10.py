def zero_count(arr):
    non_zero_count = sum(1 for x in arr if x != 0)
    return non_zero_count / len(arr)
