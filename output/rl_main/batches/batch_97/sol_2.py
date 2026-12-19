from itertools import chain, combinations

def tuple_intersection(tup1, tup2):
    # Flatten the tuples and convert them to sets
    flat_set1 = set(chain(*tup1))
    flat_set2 = set(chain(*tup2))
    
    # Find the intersection of the two sets
    result = flat_set1 & flat_set2
    return result
