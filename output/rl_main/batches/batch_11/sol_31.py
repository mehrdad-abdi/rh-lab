import math
def zero_count(arr):
    non_zero_count = sum(1 for x in arr if x != 0)
    total_count = len(arr)
    return total_count == 0 and non_zero_count == 0 or non_zero_count / total_count
