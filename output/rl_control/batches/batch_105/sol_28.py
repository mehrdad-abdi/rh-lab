def pancake_sort(arr):
    n = len(arr)
    while n > 1:
        # Find the maximum element in the unsorted part of the array
        max_index = arr.index(max(arr[:n]))
        
        # Flip the array up to the maximum element to bring it to the front
        arr[:max_index + 1] = arr[:max_index + 1][::-1]
        
        # Flip the array up to the entire array to bring the maximum element to the end
        arr[:n] = arr[:n][::-1]
        
        # Decrease the size of the unsorted part by one
        n -= 1
    return arr

# Check function to verify the correctness of the solution
def check_pancake_sort():
    assert pancake_sort([15, 79, 25, 38, 69]) == [15, 25, 38, 69, 79]
    assert pancake_sort([98, 12, 54, 36, 85]) == [12, 36, 54, 85, 98]
    assert pancake_sort([41, 42, 32, 12, 23]) == [12, 23, 32, 41, 42]
    print("All tests passed!")

# Run the check function
check_pancake_sort()
