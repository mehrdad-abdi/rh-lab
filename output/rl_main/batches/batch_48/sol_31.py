def pancake_sort(arr):
    n = len(arr)
    while n > 1:
        # Find the index of the maximum element
        max_index = 0
        for i in range(1, n):
            if arr[i] > arr[max_index]:
                max_index = i
        
        # Flip the array to move the maximum element to the beginning
        flip(arr, max_index)
        
        # Flip the array to move the maximum element to its correct position
        flip(arr, n - 1)
        
        # Decrease the size of the unsorted part
        n -= 1
    
    return arr

def flip(arr, k):
    for i in range(k // 2):
        arr[i], arr[k - 1 - i] = arr[k - 1 - i], arr[i]
