def pack_consecutive_duplicates(arr):
    if not arr:
        return []

    result = []
    current_sublist = [arr[0]]
    for i in range(1, len(arr)):
        if arr[i] == arr[i - 1]:
            current_sublist.append(arr[i])
        else:
            result.append(current_sublist)
            current_sublist = [arr[i]]

    result.append(current_sublist)
    return result

# Test cases
print(pack_consecutive_duplicates([0, 0, 1, 2, 3, 4, 4, 5, 6, 6, 6, 7, 8, 9, 4, 4]))  # Output: [[0, 0], [1], [2], [3], [4, 4], [5], [6, 6, 6], [7], [8], [9], [4, 4]]
print(pack_consecutive_duplicates([10, 10, 15, 19, 18, 18, 17, 26, 26, 17, 18, 10]))  # Output: [[10, 10], [15], [19], [18, 18], [17], [26, 26], [17], [18], [10]]
print(pack_consecutive_duplicates(['a', 'a', 'b', 'c', 'd', 'd']))  # Output: [['a', 'a'], ['b'], ['c'], ['d', 'd']]
