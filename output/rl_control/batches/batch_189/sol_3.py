def pancake_sort(lst):
    n = len(lst)
    while n > 1:
        # Find the index of the maximum element in the unsorted part
        max_index = lst.index(max(lst[:n]))
        
        # Flip the list from the start to the index of the maximum element
        lst[:max_index + 1] = lst[:max_index + 1][::-1]
        
        # Flip the entire unsorted part to move the maximum element to the end
        lst[:n] = lst[:n][::-1]
        
        # Decrease the size of the unsorted part
        n -= 1
    return lst

# Check function with provided data points
assert pancake_sort([15, 79, 25, 38, 69]) == [15, 25, 38, 69, 79]
assert pancake_sort([98, 12, 54, 36, 85]) == [12, 36, 54, 85, 98]
assert pancake_sort([41, 42, 32, 12, 23]) == [12, 23, 32, 41, 42]
