def pancake_sort(arr):
    n = len(arr)
    while n > 1:
        # Find the maximum element in arr[0..n-1]
        max_index = 0
        for i in range(1, n):
            if arr[i] > arr[max_index]:
                max_index = i
        
        # Move the maximum element to the end
        if max_index != n - 1:
            flip(arr, 0, max_index)
            flip(arr, 0, n - 1)
        
        # Decrease the size of the unsorted portion
        n -= 1
    
    return arr

# Helper function to flip elements from index i to j
def flip(arr, i, j):
    while i < j:
        arr[i], arr[j] = arr[j], arr[i]
        i += 1
        j -= 1
