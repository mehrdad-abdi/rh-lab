def pancake_sort(arr):
    def flip(arr, k):
        arr[:k] = arr[:k][::-1]
    
    n = len(arr)
    while n > 1:
        # Find the maximum element in the unsorted part
        max_index = arr.index(max(arr[:n]))
        
        # Flip the maximum element to the front
        flip(arr, max_index + 1)
        
        # Flip the entire unsorted part
        flip(arr, n)
        
        n -= 1
    return arr
