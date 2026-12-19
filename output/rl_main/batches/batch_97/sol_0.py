from collections import Counter

def tuple_intersection(tup1, tup2):
    count1 = Counter(tup1)
    count2 = Counter(tup2)
    common_elements = count1 & count2
    result = {tuple(element) for element in common_elements.elements()}
    return result
