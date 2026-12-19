def pancake_sort(arr):
    n = len(arr)
    for i in range(n, 1, -1):
        # Find the index of the maximum element in arr[0..i-1]
        max_idx = 0
        for j in range(1, i):
            if arr[j] > arr[max_idx]:
                max_idx = j

        # Flip the array from index 0 to max_idx
        arr[:max_idx+1] = arr[:max_idx+1][::-1]

        # Flip the array from index 0 to i-1
        arr[:i] = arr[:i][::-1]
