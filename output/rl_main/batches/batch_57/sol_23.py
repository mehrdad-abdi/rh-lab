def comb_sort(arr):
    gap = len(arr)
    while gap > 1:
        gap = int(gap / 1.3)
        for i in range(len(arr) - gap):
            if arr[i] > arr[i + gap]:
                arr[i], arr[i + gap] = arr[i + gap], arr[i]
    return arr
