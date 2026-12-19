def pancake_sort(arr):
    def flip(arr, i):
        for k in range(i // 2):
            arr[k], arr[i - 1 - k] = arr[i - 1 - k], arr[k]

    n = len(arr)
    for i in range(n, 1, -1):
        max_idx = i - 1
        for j in range(0, max_idx):
            if arr[j] > arr[max_idx]:
                max_idx = j
        if max_idx != i - 1:
            flip(arr, max_idx)
            flip(arr, i - 1)

# Check function to verify the correctness of the solution
def check_solution():
    assert pancake_sort([15, 79, 25, 38, 69]) == [15, 25, 38, 69, 79]
    assert pancake_sort([98, 12, 54, 36, 85]) == [12, 36, 54, 85, 98]
    assert pancake_sort([41, 42, 32, 12, 23]) == [12, 23, 32, 41, 42]
    print("All test cases passed!")

check_solution()
