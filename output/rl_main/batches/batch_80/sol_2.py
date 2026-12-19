def pancake_sort(arr):
    n = len(arr)
    while n > 1:
        # Find the index of the maximum element in arr[0..n-1]
        max_index = arr.index(max(arr[:n]))
        
        # If the maximum element is not at its correct position, flip the array from 0 to max_index + 1
        if max_index != n - 1:
            flip(arr, 0, max_index)
        
        # Flip the array from 0 to n-1 to put the maximum element at the end
        flip(arr, 0, n - 1)
        
        n -= 1
    return arr

def flip(arr, start, end):
    while start < end:
        arr[start], arr[end] = arr[end], arr[start]
        start += 1
        end -= 1
