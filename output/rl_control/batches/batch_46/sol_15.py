import math

def zero_count(lst):
    non_zero_count = sum(1 for num in lst if num != 0)
    total_count = len(lst)
    if total_count == 0:
        return 0
    return non_zero_count / total_count
