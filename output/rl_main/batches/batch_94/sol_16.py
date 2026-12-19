import math

def zero_count(arr):
    zeroes_count = 0
    non_zero_count = 0
    
    for num in arr:
        if num == 0:
            zeroes_count += 1
        else:
            non_zero_count += 1
    
    if non_zero_count == 0:
        return 0.00
    
    return zeroes_count / non_zero_count
