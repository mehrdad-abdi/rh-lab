def comb_sort(arr):
    gap = len(arr)
    shrink_factor = 1.3
    while gap > 1:
        gap = int(gap / shrink_factor)
        for i in range(len(arr) - gap):
            j = i + gap
            while j < len(arr) and arr[j] < arr[j - gap]:
                arr[j], arr[j - gap] = arr[j - gap], arr[j]
                j -= gap
    return arr
