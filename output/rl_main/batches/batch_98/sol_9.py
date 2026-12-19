def comb_sort(arr):
    gap = len(arr)
    while gap > 1:
        gap = gap // 1.3  # Reduce the gap by a factor of 1.3
        for i in range(0, len(arr) - gap):
            if arr[i] > arr[i + gap]:
                arr[i], arr[i + gap] = arr[i + gap], arr[i]
    return arr
