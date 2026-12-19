from itertools import zip_longest

def extract_index_list(l1, l2, l3):
    result = []
    for a, b, c in zip_longest(l1, l2, l3, fillvalue=None):
        if a == b == c:
            result.append(a)
    return result
