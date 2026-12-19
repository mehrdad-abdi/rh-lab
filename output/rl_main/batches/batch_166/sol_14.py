def pancake_sort(lst):
    n = len(lst)
    while n > 1:
        max_idx = lst.index(max(lst[:n]))
        if max_idx != n - 1:
            lst[:max_idx + 1] = lst[:max_idx + 1][::-1]
            lst[:n] = lst[:n][::-1]
        n -= 1
    return lst
