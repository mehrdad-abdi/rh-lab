def tuple_intersection(lst1, lst2):
    result = set()
    for tuple1 in lst1:
        for tuple2 in lst2:
            if tuple1 == tuple2:
                result.add(tuple1)
    return result
