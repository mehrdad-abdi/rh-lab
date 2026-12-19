def zero_count(arr):
    zeroes = arr.count(0)
    non_zeroes = sum(1 for x in arr if x != 0)
    return zeroes / non_zeroes
