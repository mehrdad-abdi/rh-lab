from itertools import chain

def tuple_intersection(tup1, tup2):
    set1 = set(chain(*tup1))
    set2 = set(chain(*tup2))
    common_elements = set1.intersection(set2)
    return common_elements
