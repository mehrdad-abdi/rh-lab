def comb_sort(arr):
    n = len(arr)
    gap = n // 2
    while gap > 0:
        for i in range(0, n - gap):
            if arr[i] > arr[i + gap]:
                arr[i], arr[i + gap] = arr[i + gap], arr[i]
        gap //= 2
    return arr
