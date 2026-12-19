def comb_sort(lst):
    gap = len(lst)
    shrink_factor = 1.3
    while gap > 1 or any(lst[j] > lst[j + 1] for j in range(len(lst) - 1)):
        gap = int(gap / shrink_factor)
        if gap < 1:
            gap = 1
        for i in range(len(lst) - gap):
            if lst[i] > lst[i + gap]:
                lst[i], lst[i + gap] = lst[i + gap], lst[i]
    return lst
