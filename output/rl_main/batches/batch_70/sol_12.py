import math

def comb_sort(arr):
    gap = len(arr)
    shrink_factor = 1.3
    while gap > 1:
        gap = int(math.floor(gap / shrink_factor))
        for i in range(0, len(arr) - gap):
            if arr[i] > arr[i + gap]:
                arr[i], arr[i + gap] = arr[i + gap], arr[i]
    return arr
