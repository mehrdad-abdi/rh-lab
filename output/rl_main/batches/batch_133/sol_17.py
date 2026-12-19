def pancake_sort(arr):
    n = len(arr)
    while n > 1:
        max_index = arr.index(max(arr[:n]))
        arr[:max_index+1] = arr[:max_index+1][::-1]
        max_index = arr.index(max(arr[:n]))
        arr[:n] = arr[:n][::-1]
        n -= 1
    return arr
