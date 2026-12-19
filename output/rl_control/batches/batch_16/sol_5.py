def pancake_sort(arr):
    """
    Sorts an array using the pancake sorting algorithm.
    
    Parameters:
    arr (list): The list of elements to be sorted.
    
    Returns:
    list: The sorted list.
    """
    for i in range(len(arr) - 1, 0, -1):
        # Find the index of the maximum element in arr[:i+1]
        max_index = arr.index(max(arr[:i+1]))
        
        # Flip arr[:max_index+1] to bring the maximum element to the front
        arr[:max_index+1] = arr[:max_index+1][::-1]
        
        # Flip arr[:i+1] to bring the maximum element to the end
        arr[:i+1] = arr[:i+1][::-1]
    
    return arr
