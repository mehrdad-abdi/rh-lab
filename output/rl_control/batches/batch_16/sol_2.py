def pancake_sort(arr):
    n = len(arr)
    for i in range(n, 1, -1):
        # Find the index of the largest element in arr[0..i-1]
        max_index = arr.index(max(arr[:i]))
        
        # Flip the array from 0 to max_index
        arr[:max_index+1] = arr[:max_index+1][::-1]
        
        # Flip the array from 0 to i-1
        arr[:i] = arr[:i][::-1]
    return arr
