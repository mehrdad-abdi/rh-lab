def comb_sort(arr):
    n = len(arr)
    shrink_factor = 1.3

    while n > 1:
        step = int(n / shrink_factor)
        for i in range(0, n - step, step):
            if arr[i] > arr[i + step]:
                arr[i], arr[i + step] = arr[i + step], arr[i]
        n = int(n / shrink_factor)

    return arr
