def pancake_sort(lst):
    for i in range(len(lst) - 1, 0, -1):
        max_idx = i
        for j in range(i):
            if lst[j] > lst[max_idx]:
                max_idx = j
        if max_idx != i:
            lst[:max_idx+1] = lst[:max_idx+1][::-1]
            lst[:i+1] = lst[:i+1][::-1]
    return lst
