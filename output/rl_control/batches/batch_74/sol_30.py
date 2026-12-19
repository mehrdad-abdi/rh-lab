def pancake_sort(lst):
    for i in range(len(lst) - 1, 0, -1):
        # Find the index of the largest element in the remaining unsorted part of the list
        max_index = lst.index(max(lst[:i + 1]))
        
        # Flip the list from the beginning to the index of the largest element
        lst[:max_index + 1] = lst[:max_index + 1][::-1]
        
        # Flip the entire unsorted part of the list
        lst[:i + 1] = lst[:i + 1][::-1]
    return lst
