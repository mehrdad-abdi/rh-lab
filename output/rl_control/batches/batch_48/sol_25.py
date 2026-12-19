def pancake_sort(arr):
    def flip(arr, k):
        arr[:k] = arr[:k][::-1]
    
    n = len(arr)
    while n > 1:
        # Find the index of the largest element in arr[0..n-1]
        max_index = arr.index(max(arr[:n]))
        
        # Flip the array from index 0 to max_index
        flip(arr, max_index + 1)
        
        # Flip the entire array to move the largest element to the end
        flip(arr, n)
        
        # Decrease the size of the array to be sorted
        n -= 1
    return arr
