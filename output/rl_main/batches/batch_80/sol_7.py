def pancake_sort(arr):
    n = len(arr)
    while n > 1:
        max_index = arr.index(max(arr[:n]))
        if max_index != n - 1:
            arr[:max_index + 1] = arr[:max_index + 1][::-1]
            arr[:n] = arr[:n][::-1]
        n -= 1
    return arr
