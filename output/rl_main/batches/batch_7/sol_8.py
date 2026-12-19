def comb_sort(arr):
    n = len(arr)
    shrink_factor = 1.3
    gap = n

    while gap > 1 or any(arr[i] > arr[i + 1] for i in range(n - 1)):
        gap = int(gap / shrink_factor)
        for i in range(n - gap):
            if arr[i] > arr[i + gap]:
                arr[i], arr[i + gap] = arr[i + gap], arr[i]
    return arr
