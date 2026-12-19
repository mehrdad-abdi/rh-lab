def pancake_sort(arr):
    # Implement pancake sort algorithm here
    for i in range(len(arr)):
        # Find the maximum element and its index
        max_index = arr.index(max(arr[i:]))
        
        # Flip the array to move the maximum element to the front
        arr[:max_index+1] = arr[:max_index+1][::-1]
        
        # Flip the array to move the maximum element to its correct position
        arr[:i+1] = arr[:i+1][::-1]
    return arr
