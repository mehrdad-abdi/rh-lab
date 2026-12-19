import math

def zero_count(lst):
    count = 0
    for x in lst:
        if x == 0:
            count += 1
    return count / len(lst)
