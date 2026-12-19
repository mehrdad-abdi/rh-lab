def pack_consecutive_duplicates(input_list):
    if not input_list:
        return []
    
    result = []
    current_sublist = [input_list[0]]
    
    for element in input_list[1:]:
        if element == current_sublist[-1]:
            current_sublist.append(element)
        else:
            result.append(current_sublist)
            current_sublist = [element]
    
    result.append(current_sublist)
    return result

# Check function with provided data points
assert pack_consecutive_duplicates([0, 0, 1, 2, 3, 4, 4, 5, 6, 6, 6, 7, 8, 9, 4, 4]) == [[0, 0], [1], [2], [3], [4, 4], [5], [6, 6, 6], [7], [8], [9], [4, 4]]
assert pack_consecutive_duplicates([10, 10, 15, 19, 18, 18, 17, 26, 26, 17, 18, 10]) == [[10, 10], [15], [19], [18, 18], [17], [26, 26], [17], [18], [10]]
assert pack_consecutive_duplicates(['a', 'a', 'b', 'c', 'd', 'd']) == [['a', 'a'], ['b'], ['c'], ['d', 'd']]
