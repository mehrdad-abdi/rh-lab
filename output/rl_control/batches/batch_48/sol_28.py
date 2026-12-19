def pancake_sort(arr):
    # Function to flip the array from start to index i
    def flip(arr, i):
        start = 0
        while start < i:
            arr[start], arr[i] = arr[i], arr[start]
            start += 1
            i -= 1

    # Function to find the index of the maximum element in arr[0..n-1]
    def find_max_index(arr, n):
        max_index = 0
        for i in range(1, n):
            if arr[i] > arr[max_index]:
                max_index = i
        return max_index

    # Perform the pancake sort
    for i in range(len(arr) - 1, 0, -1):
        # Flip the array so that the largest element is at the beginning
        flip(arr, find_max_index(arr, i + 1))
        # Flip the array so that the largest element is at the end
        flip(arr, i)
    return arr
