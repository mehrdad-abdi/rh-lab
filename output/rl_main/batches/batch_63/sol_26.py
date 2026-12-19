from collections import Counter

def tuple_intersection(list1, list2):
    set1 = set(tuple1)
    set2 = set(tuple2)
    common_elements = set1.intersection(set2)
    result = [tuple(elem) for elem in common_elements]
    return Counter(result)
