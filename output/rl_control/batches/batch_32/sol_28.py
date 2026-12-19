def pancake_sort(arr):
    def flip(arr, k):
        arr[:k] = arr[:k][::-1]
        arr[k:] = arr[k:][::-1]
    
    n = len(arr)
    for i in range(n, 1, -1):
        # Find the index of the maximum element in the unsorted part
        max_index = arr.index(max(arr[:i]))
        # Flip the array from 0 to max_index
        flip(arr, max_index + 1)
        # Flip the array from 0 to i-1
        flip(arr, i)
    return arr
