def pancake_sort(arr):
    for i in range(len(arr)):
        # Find the index of the maximum element in the unsorted portion
        max_idx = i
        for j in range(i + 1, len(arr)):
            if arr[j] > arr[max_idx]:
                max_idx = j
        
        # Flip the array up to the max element to move it to the front
        arr[:max_idx + 1] = arr[:max_idx + 1][::-1]
        
        # Flip the array to bring the max element to its final position
        arr[:i + 1] = arr[:i + 1][::-1]
    
    return arr
