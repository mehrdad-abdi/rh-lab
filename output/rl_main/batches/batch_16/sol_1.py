def pancake_sort(arr):
    n = len(arr)
    while n > 1:
        max_index = arr.index(max(arr[:n]))
        if max_index != 0:
            arr = arr[:max_index+1][::-1] + arr[max_index+1:]
        arr = arr[:n][::-1] + arr[n:]
        n -= 1
    return arr
