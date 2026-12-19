def count_reverse_pairs(arr):
    """
    Counts the number of reverse string pairs in a given list of strings.
    
    Parameters:
    arr (list): A list of strings.
    
    Returns:
    int: The count of reverse string pairs.
    """
    count = 0
    n = len(arr)
    for i in range(n):
        for j in range(i + 1, n):
            if arr[i] == arr[j][::-1]:
                count += 1
    return count

# Test cases
assert count_reverse_pairs(["julia", "best", "tseb", "for", "ailuj"]) == 2
assert count_reverse_pairs(["geeks", "best", "for", "skeeg"]) == 1
assert count_reverse_pairs(["makes", "best", "sekam", "for", "rof"]) == 2
