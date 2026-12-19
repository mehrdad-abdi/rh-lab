from collections import Counter

def tuple_intersection(list1, list2):
    counter1 = Counter(tuple1)
    counter2 = Counter(tuple2)
    intersection = counter1 & counter2
    return set(intersection.elements())
