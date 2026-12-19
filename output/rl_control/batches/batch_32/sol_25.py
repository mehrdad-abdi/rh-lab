def pancake_sort(arr):
    n = len(arr)
    for i in range(n, 1, -1):
        # Find the index of the maximum element in arr[0..i-1]
        max_index = 0
        for j in range(1, i):
            if arr[j] > arr[max_index]:
                max_index = j
        
        # Move the maximum element to the end of arr[0..i-1]
        if max_index != i - 1:
            arr[0:max_index + 1] = arr[max_index:max_index + 1][::-1]
            arr[0:i] = arr[i][::-1]
    return arr
