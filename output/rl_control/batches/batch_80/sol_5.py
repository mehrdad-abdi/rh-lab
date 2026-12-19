def pancake_sort(arr):
    for size in range(len(arr), 1, -1):
        # Find the index of the largest element
        max_index = arr.index(max(arr[:size]))
        
        # Flip the array from the start to the largest element
        arr[:max_index + 1] = arr[:max_index + 1][::-1]
        
        # Flip the entire array to move the largest element to the end
        arr[:size] = arr[:size][::-1]
    return arr

# Test cases
assert pancake_sort([15, 79, 25, 38, 69]) == [15, 25, 38, 69, 79]
assert pancake_sort([98, 12, 54, 36, 85]) == [12, 36, 54, 85, 98]
assert pancake_sort([41, 42, 32, 12, 23]) == [12, 23, 32, 41, 42]
