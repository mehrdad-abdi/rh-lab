from collections import Counter

def tuple_intersection(tup_list1, tup_list2):
    counter1 = Counter(element for tup in tup_list1 for element in tup)
    counter2 = Counter(element for tup in tup_list2 for element in tup)
    intersection_counter = counter1 & counter2
    return set(intersection_counter.elements())
