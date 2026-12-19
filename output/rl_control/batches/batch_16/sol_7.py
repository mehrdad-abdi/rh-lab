def pancake_sort(lst):
    def flip(lst, i):
        j = 0
        while j < i // 2:
            lst[j], lst[i - j - 1] = lst[i - j - 1], lst[j]
            j += 1

    n = len(lst)
    for i in range(n, 1, -1):
        max_index = lst.index(max(lst[:i]))
        if max_index != i - 1:
            flip(lst, max_index)
            flip(lst, i - 1)
    return lst
