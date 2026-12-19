def pancake_sort(arr):
    n = len(arr)
    while n > 1:
        # Find the maximum element in the unsorted part of the array
        max_index = 0
        for i in range(1, n):
            if arr[i] > arr[max_index]:
                max_index = i
        
        # Flip the array to move the maximum element to the beginning
        flip(arr, 0, max_index)
        
        # Flip the array to move the maximum element to its correct position
        flip(arr, 0, n - 1)
        
        n -= 1
    return arr

def flip(arr, start, end):
    while start < end:
        arr[start], arr[end] = arr[end], arr[start]
        start += 1
        end -= 1
