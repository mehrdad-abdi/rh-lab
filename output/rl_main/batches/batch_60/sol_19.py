def pancake_sort(arr):
    n = len(arr)
    while n > 1:
        # Find the maximum element in arr[0..n-1]
        max_index = 0
        for i in range(1, n):
            if arr[i] > arr[max_index]:
                max_index = i
        
        # If max_index is not the first element, flip arr[0..max_index]
        if max_index != 0:
            reverse(arr, 0, max_index)
        
        # Flip arr[0..n-1] to move the largest element to its correct position
        reverse(arr, 0, n-1)
        
        # Decrease n by 1
        n -= 1
    return arr

def reverse(arr, start, end):
    while start < end:
        arr[start], arr[end] = arr[end], arr[start]
        start += 1
        end -= 1
