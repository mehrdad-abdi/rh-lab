def tuple_intersection(tup1, tup2):
    result = set()
    for element in tup1:
        for other_element in tup2:
            if element == other_element:
                result.add(element)
    return result
