def pancake_sort(lst):
    n = len(lst)
    while n > 1:
        max_index = lst.index(max(lst[:n]))
        lst[:max_index + 1] = lst[:max_index + 1][::-1]
        lst[:n] = lst[:n][::-1]
        n -= 1
    return lst
