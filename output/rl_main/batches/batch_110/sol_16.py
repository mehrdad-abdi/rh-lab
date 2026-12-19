from itertools import groupby

def pack_consecutive_duplicates(lst):
    result = []
    for key, group in groupby(lst):
        result.append(list(group))
    return result
