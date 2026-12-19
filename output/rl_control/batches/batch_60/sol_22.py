def pancake_sort(arr):
    def flip(arr, k):
        for i in range(0, k // 2):
            arr[i], arr[k - i - 1] = arr[k - i - 1], arr[i]
    
    n = len(arr)
    while n > 1:
        # Find the maximum element in arr[0..n-1]
        max_idx = 0
        for i in range(1, n):
            if arr[i] > arr[max_idx]:
                max_idx = i
        
        # Flip the array from 0 to max_idx
        flip(arr, max_idx)
        print("Flipped", arr, "from 0 to", max_idx)
        
        # Flip the array from 0 to n-1
        flip(arr, n - 1)
        print("Flipped", arr, "from 0 to", n - 1)
        
        n -= 1
    return arr
