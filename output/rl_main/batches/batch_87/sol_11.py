from collections import Counter

def tuple_intersection(tup1, tup2):
    counter1 = Counter(tuple1)
    counter2 = Counter(tuple2)
    intersection = counter1 & counter2
    result = set()
    for key in intersection:
        result.add(key)
    return result
