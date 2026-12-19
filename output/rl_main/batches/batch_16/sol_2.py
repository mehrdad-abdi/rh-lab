def pancake_sort(arr):
    n = len(arr)
    for i in range(n, 1, -1):
        # Find the index of the largest element in arr[:i]
        max_index = i - 1
        for j in range(i - 2, -1, -1):
            if arr[j] > arr[max_index]:
                max_index = j
        # Flip the array from 0 to max_index + 1
        arr[:max_index + 1] = arr[:max_index + 1][::-1]
        # Flip the array from 0 to i - 1
        arr[:i] = arr[:i][::-1]
    return arr
