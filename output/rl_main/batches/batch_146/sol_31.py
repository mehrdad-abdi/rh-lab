from collections import Counter

def tuple_intersection(tup1, tup2):
    count1 = Counter(tup1)
    count2 = Counter(tup2)
    intersection = count1 & count2
    return set(intersection.elements())
