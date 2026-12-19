def tuple_intersection(list1, list2):
    result = set()
    for tup1 in list1:
        for tup2 in list2:
            if tup1 == tup2 or tup1 == tuple(sorted(tup2)):
                result.add(tup1)
                break
    return result
