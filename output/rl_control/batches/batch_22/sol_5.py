def pancake_sort(lst):
    def flip(lst, start, end):
        while start < end:
            lst[start], lst[end] = lst[end], lst[start]
            start += 1
            end -= 1
    
    for i in range(len(lst) - 1, 0, -1):
        # Find the index of the maximum element in the remaining unsorted part
        max_index = lst.index(max(lst[:i+1]))
        
        # Move the maximum element to the beginning of the unsorted part
        flip(lst, 0, max_index)
        
        # Move the maximum element to its correct position
        flip(lst, 0, i)
    
    return lst
