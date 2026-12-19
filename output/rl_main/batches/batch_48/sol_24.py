def pancake_sort(arr):
    n = len(arr)
    while n > 1:
        # Find the index of the maximum element
        max_index = 0
        for i in range(1, n):
            if arr[i] > arr[max_index]:
                max_index = i
        
        # Flip the array from 0 to the max_index
        reverse(arr, 0, max_index)
        
        # Flip the array from 0 to n-1
        reverse(arr, 0, n-1)
        
        n -= 1
    return arr

def reverse(arr, start, end):
    while start < end:
        arr[start], arr[end] = arr[end], arr[start]
        start += 1
        end -= 1
