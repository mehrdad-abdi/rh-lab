def pack_consecutive_duplicates(lst):
    result = []
    current_sublist = []
    for element in lst:
        if not current_sublist or element != current_sublist[-1]:
            current_sublist.append(element)
        else:
            result.append(current_sublist)
            current_sublist = [element]
    if current_sublist:
        result.append(current_sublist)
    return result

# Test cases
assert pack_consecutive_duplicates([0, 0, 1, 2, 3, 4, 4, 5, 6, 6, 6, 7, 8, 9, 4, 4])==[[0, 0], [1], [2], [3], [4, 4], [5], [6, 6, 6], [7], [8], [9], [4, 4]]
assert pack_consecutive_duplicates([10, 10, 15, 19, 18, 18, 17, 26, 26, 17, 18, 10])==[[10, 10], [15], [19], [18, 18], [17], [26, 26], [17], [18], [10]]
assert pack_consecutive_duplicates(['a', 'a', 'b', 'c', 'd', 'd'])==[['a', 'a'], ['b'], ['c'], ['d', 'd']]
