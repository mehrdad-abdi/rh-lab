def pancake_sort(arr):
    for i in range(len(arr)):
        # Find the index of the maximum element in the remaining unsorted part
        max_index = arr.index(max(arr[-i:]))
        
        # Flip the array from the beginning to the index of the maximum element
        arr[:max_index+1] = arr[:max_index+1][::-1]
        
        # Flip the array from the beginning to the start of the unsorted part
        arr[:i+1] = arr[:i+1][::-1]
    return arr
