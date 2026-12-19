import math

def zero_count(lst):
    # Initialize counters for zeroes and non-zeroes
    zero_count = 0
    non_zero_count = 0
    
    # Iterate through the list
    for num in lst:
        if num == 0:
            zero_count += 1
        else:
            non_zero_count += 1
    
    # Calculate the ratio
    ratio = zero_count / non_zero_count if non_zero_count != 0 else 0
    
    return ratio
