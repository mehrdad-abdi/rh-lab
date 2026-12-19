def pancake_sort(arr):
    def flip(arr, k):
        for i in range(k // 2):
            arr[i], arr[k - 1 - i] = arr[k - 1 - i], arr[i]
    
    n = len(arr)
    while n > 1:
        # Find the index of the maximum element in arr[0...n-1]
        max_index = arr.index(max(arr[:n]))
        
        # Flip the maximum element to its correct position
        flip(arr, max_index)
        
        # Flip the entire array to move the maximum element to the end
        flip(arr, n - 1)
        
        n -= 1
    return arr
