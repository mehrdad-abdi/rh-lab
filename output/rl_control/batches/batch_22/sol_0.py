def pancake_sort(arr):
    def reverse(arr, start, end):
        while start < end:
            arr[start], arr[end] = arr[end], arr[start]
            start += 1
            end -= 1

    n = len(arr)
    for i in range(n, 0, -1):
        # Find the index of the maximum element in the remaining unsorted array
        max_index = arr.index(max(arr[:i+1]))
        if max_index != i:
            # Flip the array up to the maximum element
            reverse(arr, 0, max_index)
            # Flip the entire array to move the maximum element to its correct position
            reverse(arr, 0, i)
    return arr
