import math

def comb_sort(arr):
    n = len(arr)
    gap = n
    shrink_factor = 1.3
    while gap > 1 or any(arr[j] > arr[j + 1] for j in range(0, n - gap, 1)):
        gap = math.floor(gap / shrink_factor)
        for j in range(0, n - gap, 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    return arr
