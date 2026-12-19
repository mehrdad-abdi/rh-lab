from itertools import chain

def tuple_intersection(tup_list1, tup_list2):
    # Convert each tuple list to a set of tuples for easy intersection
    set1 = set(chain(*tup_list1))
    set2 = set(chain(*tup_list2))
    
    # Find the intersection of the two sets
    result = set1 & set2
    return result
