from collections import Counter

def tuple_intersection(tup1, tup2):
    counter1 = Counter(tup1)
    counter2 = Counter(tup2)
    intersection = counter1 & counter2
    result = set()
    for key in intersection.keys():
        result.add(key)
    return result
