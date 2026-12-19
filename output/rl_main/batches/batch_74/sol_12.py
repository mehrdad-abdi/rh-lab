def zero_count(arr):
    zeroes = sum(1 for num in arr if num == 0)
    non_zeroes = sum(1 for num in arr if num != 0)
    return zeroes / non_zeroes if non_zeroes else 0.0
