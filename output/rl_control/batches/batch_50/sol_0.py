def pancake_sort(lst):
    for i in range(len(lst)):
        max_index = lst.index(max(lst[:i+1]))
        lst[:max_index+1] = lst[:max_index+1][::-1]
        lst[:i+1] = lst[:i+1][::-1]
    return lst
