def pancake_sort(arr):
    def flip(arr, k):
        for i in range(k // 2):
            arr[i], arr[k - i - 1] = arr[k - i - 1], arr[i]
    
    n = len(arr)
    while n > 1:
        # Find the maximum element
        max_idx = 0
        for i in range(1, n):
            if arr[i] > arr[max_idx]:
                max_idx = i
        
        # Flip the array to move the maximum element to the end
        flip(arr, max_idx)
        
        # Flip the array to move the maximum element to the start
        flip(arr, n - 1)
        
        n -= 1
    return arr
