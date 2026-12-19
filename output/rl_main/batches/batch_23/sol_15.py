import math

def comb_sort(lst):
    gap = len(lst)
    shrink_factor = 1.3
    while gap > 1:
        gap = int(math.floor(gap / shrink_factor))
        for i in range(0, len(lst) - gap, gap):
            j = i + gap
            while j < len(lst) and lst[j] < lst[i]:
                lst[i], lst[j] = lst[j], lst[i]
                j += gap
    return lst
