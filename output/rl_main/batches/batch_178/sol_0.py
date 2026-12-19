def tuple_intersection(tup1, tup2):
    result = set()
    for tup in tup1:
        for sub_tup in tup2:
            if tup == sub_tup:
                result.add(tup)
                break
    return result
