def tuple_intersection(tup1, tup2):
    intersection = set()
    for tuple1_element in tup1:
        for tuple2_element in tup2:
            if tuple1_element == tuple2_element:
                intersection.add(tuple1_element)
    return intersection
