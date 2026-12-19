def pancake_sort(arr):
    n = len(arr)
    while n > 1:
        # Find the index of the maximum element in arr[0:n]
        max_index = arr.index(max(arr[:n]))
        
        # Flip the array from 0 to max_index + 1 to move the maximum element to the front
        arr[:max_index + 1] = arr[:max_index + 1][::-1]
        
        # Flip the array from 0 to n to move the maximum element to its correct position
        arr[:n] = arr[:n][::-1]
        
        # Decrease the size of the unsorted portion
        n -= 1
    return arr

# Test cases
assert pancake_sort([15, 79, 25, 38, 69]) == [15, 25, 38, 69, 79]
assert pancake_sort([98, 12, 54, 36, 85]) == [12, 36, 54, 85, 98]
assert pancake_sort([41, 42, 32, 12, 23]) == [12, 23, 32, 41, 42]
