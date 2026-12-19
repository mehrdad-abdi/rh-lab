def pancake_sort(lst):
    for i in range(len(lst) - 1, 0, -1):
        # Find the index of the maximum element in the unsorted part
        max_index = i
        for j in range(i - 1, -1, -1):
            if lst[j] > lst[max_index]:
                max_index = j
        
        # Flip the list up to the max element to bring it to the front
        lst[:max_index + 1] = lst[:max_index + 1][::-1]
        
        # Flip the whole list to move the max element to its correct position
        lst[:i + 1] = lst[:i + 1][::-1]
    return lst
