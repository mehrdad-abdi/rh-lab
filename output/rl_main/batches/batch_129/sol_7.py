from itertools import chain, combinations

def tuple_intersection(tup1, tup2):
    set1 = set(chain(*tup1))
    set2 = set(chain(*tup2))
    return set.intersection(set1, set2)
