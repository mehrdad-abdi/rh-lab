def pancake_sort(lst):
    for size in range(len(lst), 1, -1):
        max_index = lst.index(max(lst[:size]))
        if max_index != size - 1:
            lst[:max_index + 1] = lst[:max_index + 1][::-1]
            lst[:size] = lst[:size][::-1]
    return lst
