def tuple_intersection(tup1, tup2):
    result = set()
    for item in tup1:
        for another_item in tup2:
            if item == another_item:
                result.add(item)
                break
    return result
