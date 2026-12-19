from itertools import chain

def tuple_intersection(tuples_list1, tuples_list2):
    # Convert each list of tuples to a set of tuples for easy intersection
    set1 = set(chain.from_iterable(tuples_list1))
    set2 = set(chain.from_iterable(tuples_list2))
    # Find the intersection of the two sets
    result = set1 & set2
    # Return the result as a set of tuples
    return result
