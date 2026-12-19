from collections import Counter

def tuple_intersection(tuples1, tuples2):
    counter1 = Counter(tup for tup in tuples1)
    counter2 = Counter(tup for tup in tuples2)
    intersection = counter1 & counter2
    return {tuple(key) for key in intersection}
