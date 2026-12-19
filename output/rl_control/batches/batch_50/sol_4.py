def pancake_sort(arr):
    for n in range(len(arr), 1, -1):
        # Find the index of the maximum element in the unsorted part
        max_index = arr.index(max(arr[:n]))
        
        # Reverse the subarray from 0 to max_index
        arr[:max_index+1] = arr[:max_index+1][::-1]
        
        # Reverse the subarray from 0 to n-1
        arr[:n] = arr[:n][::-1]
    return arr
