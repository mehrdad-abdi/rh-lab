def pancake_sort(lst):
    n = len(lst)
    while n > 1:
        max_index = lst.index(max(lst[:n]))
        if max_index != n - 1:
            # Flip the array up to the maximum element
            lst[:max_index + 1] = lst[:max_index + 1][::-1]
            # Flip the array up to the whole array (this time, from the beginning to n-1)
            lst[:n] = lst[:n][::-1]
        n -= 1
    return lst
