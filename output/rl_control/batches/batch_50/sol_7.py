def pancake_sort(arr):
    def flip(arr, i):
        start = 0
        while start < i:
            arr[start], arr[i] = arr[i], arr[start]
            start += 1
            i -= 1

    n = len(arr)
    while n > 1:
        # Find the index of the maximum element in arr[0..n-1]
        max_index = arr.index(max(arr[:n]))
        
        # Move the maximum element to the front
        flip(arr, max_index)
        
        # Move the maximum element to its correct position
        flip(arr, n - 1)
        
        # Decrease the size of the unsorted part
        n -= 1

    return arr
