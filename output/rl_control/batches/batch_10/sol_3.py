def comb_sort(arr):
    n = len(arr)
    gap = n // 2
    swapped = True

    while gap > 0 and swapped:
        swapped = False
        for i in range(n - gap):
            if arr[i] > arr[i + gap]:
                arr[i], arr[i + gap] = arr[i + gap], arr[i]
                swapped = True
        gap //= 2
    return arr
