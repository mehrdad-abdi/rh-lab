def pancake_sort(arr):
    n = len(arr)
    while n > 1:
        # Find the index of the largest element in the unsorted part
        max_index = 0
        for i in range(1, n):
            if arr[i] > arr[max_index]:
                max_index = i
        
        # Flip the array up to the largest element
        if max_index != n - 1:
            flip(arr, 0, max_index)
            print(f"Flipped {arr[0:max_index+1]}")
        
        # Flip the entire unsorted part
        flip(arr, 0, n - 1)
        print(f"Flipped {arr[0:n]}")
        n -= 1
    return arr

def flip(arr, start, end):
    while start < end:
        arr[start], arr[end] = arr[end], arr[start]
        start += 1
        end -= 1
