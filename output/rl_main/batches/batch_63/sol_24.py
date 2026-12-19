def tuple_intersection(tup_list1, tup_list2):
    result = set()
    for tup in tup_list1:
        for t in tup_list2:
            if tup == t:
                result.add(tup)
    return result
