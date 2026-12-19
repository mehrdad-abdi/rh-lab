def pancake_sort(lst):
    n = len(lst)
    while n > 1:
        max_index = n - 1
        for i in range(n - 2, -1, -1):
            if lst[i] > lst[max_index]:
                max_index = i
        if max_index != n - 1:
            lst[0:max_index + 1] = lst[max_index::-1]
            lst[0:n - 1] = lst[n - 1::-1]
        n -= 1
    return lst
