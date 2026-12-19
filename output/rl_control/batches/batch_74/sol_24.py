def pancake_sort(lst):
    n = len(lst)
    while n > 1:
        # Find the maximum element in the remaining unsorted part of the list
        max_index = lst.index(max(lst[:n]))
        
        # Flip the maximum element to the front
        lst[:max_index+1] = lst[:max_index+1][::-1]
        
        # Flip the entire remaining unsorted part
        lst[:n] = lst[:n][::-1]
        
        n -= 1
    return lst
