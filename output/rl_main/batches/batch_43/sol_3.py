import math

def comb_sort(arr):
    n = len(arr)
    gap = n
    shrink_factor = 1.3
    while gap > 1 or any(arr[i] > arr[i+1] for i in range(n-1)):
        gap = int(gap / shrink_factor)
        if gap < 1:
            gap = 1
        for i in range(n - gap):
            if arr[i] > arr[i + gap]:
                arr[i], arr[i + gap] = arr[i + gap], arr[i]
    return arr
