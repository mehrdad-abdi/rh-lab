def comb_sort(arr):
    n = len(arr)
    gap = n // 1.3
    shrink_factor = 1.3
    swapped = True

    while gap > 0 or swapped:
        if gap > 0:
            swapped = False
            for i in range(0, n - gap):
                if arr[i] > arr[i + gap]:
                    arr[i], arr[i + gap] = arr[i + gap], arr[i]
                    swapped = True
        gap //= shrink_factor
    return arr
