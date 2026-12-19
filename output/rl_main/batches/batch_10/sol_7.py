def comb_sort(array):
    gap = len(array) // 1.3
    while gap > 0:
        for i in range(0, len(array) - gap):
            if array[i] > array[i + gap]:
                array[i], array[i + gap] = array[i + gap], array[i]
        gap = gap // 1.3
    return array
