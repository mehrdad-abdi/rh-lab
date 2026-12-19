import math

def comb_sort(arr):
    gap = len(arr)
    shrink_factor = 1.3
    is_sorted = False

    while not is_sorted:
        gap = int(math.floor(gap / shrink_factor))
        if gap < 1:
            gap = 1

        is_sorted = True
        for i in range(0, len(arr) - gap):
            if arr[i] > arr[i + gap]:
                arr[i], arr[i + gap] = arr[i + gap], arr[i]
                is_sorted = False

    return arr

# Test cases
assert comb_sort([5, 15, 37, 25, 79]) == [5, 15, 25, 37, 79]
assert comb_sort([41, 32, 15, 19, 22]) == [15, 19, 22, 32, 41]
assert comb_sort([99, 15, 13, 47]) == [13, 15, 47, 99]
