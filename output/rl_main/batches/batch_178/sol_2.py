from collections import Counter

def tuple_intersection(tuples_list1, tuples_list2):
    counter1 = Counter(tuple(t) for t in tuples_list1)
    counter2 = Counter(tuple(t) for t in tuples_list2)
    common_elements = counter1 & counter2
    return common_elements.keys()
